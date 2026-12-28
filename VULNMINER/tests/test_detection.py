"""Reglas directas, análisis de archivo completo y datos seguros de entrenamiento."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest
from types import SimpleNamespace

import joblib
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "scripts")]

import train
from vulnminer.catalog import API_2023, OWASP_2025, REMEDIATION
from vulnminer.controls import SUFFIXES, unused_controls
from vulnminer.dataset import load_dataset
from vulnminer.policy import SEVERITY_LEVELS
from vulnminer.rules import CONTROL_RULES, RULES, rule_matches
from vulnminer.scanner import _html_document, analyze_code, evidences_for, scan
from vulnminer.splitting import SAFE_PROJECTS_PROVENANCE, load_or_create_splits

VULNERABLE = {
    "sql_concatenation": [
        "db.query(\"SELECT * FROM users WHERE name = '\" + name + \"'\");",
        'return $db->query("SELECT * FROM orders ORDER BY " . $value);',
        "String sql = \"DELETE FROM users WHERE id = \" + id;",
    ],
    "sql_interpolation": [
        'cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")',
        "await client.query(`SELECT * FROM users WHERE id = ${id}`);",
    ],
    "predictable_random": [
        "const resetCode = Math.floor(Math.random() * 900000);",
        "String token = String.valueOf(new Random().nextInt());",
    ],
    "weak_password_hash": ["return md5($password);"],
    "secret_logged": ["console.log(password);", 'logger.info("clave %s", user_token)'],
    "html_concatenation": ['return "<p>" + comment + "</p>";'],
    "cors_wildcard": ['res.header("Access-Control-Allow-Origin", "*");'],
    "hardcoded_password_check": ['if (password === "admin123") {'],
    "fail_open": [
        "try:\n    check(user)\nexcept Exception:\n    return True",
        "try { check(user); } catch (e) { return true; }",
    ],
    "error_detail_returned": [
        "try:\n    run()\nexcept Exception as exc:\n    return str(exc)",
        "try { run(); } catch (err) { return err.message; }",
    ],
    "default_credential": [
        "configService.set('ADMIN_PASSWORD', 'changeme');",
        "define('DB_PASSWORD', 'root1234');",
    ],
    "signing_literal": ['Jwts.builder().signWith(HS256, "my-signing-key-2024").compact();'],
    "path_concatenation": [
        "return fs.readFileSync('/srv/reports/' + name);",
        "return file_get_contents('/srv/reports/' . $name);",
        'return open("/srv/reports/" + name).read()',
    ],
    "debug_enabled": [
        "app.set('debug', true);",
        "return ['debug' => true];",
        'app.run(host="0.0.0.0", debug=True)',
    ],
    "tls_verification_disabled": ["requests.get(url, headers=headers, verify=False)"],
    "mass_assignment": [
        "Object.assign(order, req.body);",
        "await Order.create(req.body);",
        "$order->update($request->all());",
    ],
    "role_parameter": ["if (role === 'admin') {", 'if ("admin".equals(role)) {'],
}
SAFE = [
    'db.query("SELECT * FROM users WHERE name = ?", [name]);',
    'cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))',
    'String sql = "SELECT * FROM " + TABLE_NAME;',
    'String sql = "SELECT id, name " + "FROM users";',
    "const color = palette[Math.floor(Math.random() * palette.length)];",
    "const digest = md5(fileContent);",
    'logger.info("Pedido creado", { orderId });',
    'System.out.println("Pedido creado: " + orderId);',
    'return "<p>" + escapeHtml(comment) + "</p>";',
    'res.header("Access-Control-Allow-Origin", "https://tienda.example.com");',
    'if (password === "") {',
    'const fields = ["password", "email"];',
    "// db.query(\"SELECT * FROM users WHERE id = \" + id)",
    "try { check(user); } catch (e) { return false; }",
    "configService.set('ADMIN_PASSWORD', process.env.ADMIN_PASSWORD);",
    "config.set('password', '${ADMIN_PASSWORD}');",
    "Jwts.builder().signWith(HS256, signingKey).compact();",
    "return fs.readFileSync('/srv/reports/' + REPORT_NAME);",
    "return fs.readFileSync('/srv/reports/' + path.basename(name));",
    "app.set('debug', false);",
    "app.run(debug=settings.DEBUG)",
    "requests.get(url, verify=ca_bundle)",
    "$verify = false;",
    "Object.assign({}, req.body);",
    "Object.assign(order, { name: req.body.name });",
    "await orderService.create(req.body);",
    "$order->update($request->validated());",
    "if (req.user.role === 'admin') {",
]
# (extensión, código, tipo esperado): lo que una función con control sin usar no debe confundir.
CONTROLS = [
    (".py", "def show(actor, invoice_id):\n    return db.get(invoice_id)\n", "identity"),
    (".py", "def export(actor):\n    return run()\n", "identity_weak"),
    (".ts", "show(user: User, id: string) {\n  return this.repo.findOneBy({ id });\n}", "identity"),
    (".php", "<?php\nfunction login($email, $password) { return find($email); }", "credential"),
    (".java", "void hook(String body, String signature) { save(body); }", "integrity"),
    # El nombre solo aparece en un comentario: sigue sin usarse.
    (".js", "function login(email, password) {\n  // TODO: password\n  return find(email);\n}", "credential"),
    # Una URL no es un comentario.
    (".java", 'String c(String u, String token) { return get("http://x/" + u + token); }', None),
    (".js", "function login(email, password) { return `${email}:${password}`; }", None),
    # Ni un mensaje ni un campo de otro objeto son el parámetro.
    (".js", "function login(email, password) { return fail('wrong password'); }", "credential"),
    (".ts", "login(mail: string, password: string) { return this.find(mail).password; }", "credential"),
    # Los usa sin nombrarlos.
    (".py", "def login(email, password):\n    return check(**locals())\n", None),
    (".js", "function login(email, password) { return check(...arguments); }", None),
    (".php", "<?php\nfunction login($a, $password) { return check(compact('a', 'password')); }", None),
    (".js", "function login(email, _password) { return find(email); }", None),
    (".js", "users.forEach((user) => { count += 1; });", None),
    (".php", "<?php\n$run = function () use ($user) { return find(1); };", None),
    # Las llaves del tipo de retorno no son el cuerpo.
    (
        ".ts",
        "async login(mail: string, password: string): Promise<{ token: string }> { return sign(mail, password); }",
        None,
    ),
    (".ts", "login(mail: string, password: string): { a: string } | { b: string } { return sign(mail); }", "credential"),
    (".ts", "interface Auth { login(mail: string, password: string): Promise<{ token: string }>; }", None),
    # Parámetros que envía el cliente o desestructurados.
    (".ts", "login(@Body('mail') mail: string, @Body('password') password: string) { return sign(mail); }", "credential"),
    (".js", "const login = async ({ email, password: secret }) => { return sign(email, secret); };", None),
    (".js", "const login = async ({ email, password = '' }) => { return sign(email); };", "credential"),
    (".js", "const publicUser = ({ password, ...user }) => { return user; };", None),
    # Quien siempre deniega no necesita mirar el control; quien siempre acepta, sí.
    (".py", "def show(actor, invoice_id):\n    raise NotImplementedError\n", None),
    (".py", "def check(password):\n    return False\n", None),
    (".py", "def check(password):\n    return True\n", "credential"),
    (".php", "<?php\nfunction check(array $credentials): bool {\n  // Lo hace el guard.\n  return false;\n}", None),
    (".ts", "const isValid = (token: string): boolean => {\n  return true;\n};", "credential"),
    (
        ".py",
        "def show(invoice_id, user=Depends(require_roles('admin'))):\n    return db.get(invoice_id)\n",
        None,
    ),
    (
        ".java",
        "@Override\npublic Invoice load(User user, Long invoiceId) { return find(invoiceId); }",
        None,
    ),
    # El permiso se comprueba en otra parte: aviso bajo si es una anotación, nada si es aquí.
    (
        ".java",
        "@PreAuthorize(\"@invoices.isOwner(#id)\")\npublic Invoice show(User user, Long id) { return find(id); }",
        "identity_weak",
    ),
    (
        ".php",
        "<?php\nfunction show(User $user, int $id) { $this->authorize('view', $id); return find($id); }",
        None,
    ),
    (".ts", "show(req: Request, user: User, id: string) { return find(id, req.user.sub); }", None),
    # Una ruta «admin» no comprueba nada.
    (".js", "@Get('admin/:id')\nshow(user, id) { return find(id); }", "identity"),
    # Imprimir el id de un objeto ya cargado no es buscarlo.
    (".php", "<?php\nfunction toArray(Song $song, User $user) { return ['id' => $song->id]; }", "identity_weak"),
    (".py", "def report(request, user):\n    return find(request.GET['report_id'])\n", "identity"),
    # Reemplazar al usuario por el dueño del pedido no es comprobarlo; hacerlo en una rama, quizá.
    (
        ".py",
        "def show(request, order_id, user=None):\n    order = load(order_id)\n    user = order.user\n    return order, user.email\n",
        "identity",
    ),
    (".py", "def show(order_id, user=None):\n    user = user or guest()\n    return load(order_id, user)\n", None),
    (
        ".py",
        "def show(order_id, user=None):\n    if DEBUG:\n        user = guest()\n    return load(order_id, user)\n",
        None,
    ),
    # pytest inyecta las fixtures por su nombre.
    (".py", "async def test_profile(client, token):\n    assert client.get('/me')\n", None),
    # La firma la impone el framework o declara un campo.
    (".ts", "constructor(private readonly user: User) { this.ready = true; }", None),
    (".php", "<?php\nfunction __construct(private User $user, int $id) { $this->load($id); }", None),
    (".php", "<?php\n#[Override]\npublic function show(User $user, int $id) { return find($id); }", None),
    (
        ".php",
        "<?php\nnamespace App\\Policies;\nfunction delete(User $user, int $id) { return find($id)->open; }",
        None,
    ),
    (".py", "def broken(actor:\n", None),
    (".go", "func login(password string) { return }", None),
]
# Fragmentos que, repetidos hasta 40 KB, cuelgan un patrón o un recorrido sin acotar.
HOSTILE = (
    "'select from ",
    "'<a",
    "print('a',",
    "catch(",
    "catch(e){return ",
    "X.create(",
    "signWith(" + " " * 30_000,
    "'debug'" + " " * 30_000,
    "f(user){",
    "f(user){/*",
    "f(" + "()" * 15_000,
    "a" + " " * 30_000 + "(",
    "f(" + "@a " * 10_000 + "user){}",
    "def f(user):\n return " + "a+" * 1_500 + "a\n",
    "def f(user):\n return " + "-" * 1_500 + "a\n",
)
# (nombre, código, si el archivo entero tiene algo que puntuar).
WHOLE_FILES = [
    ("__init__.py", "from .orders import *\nfrom .users import (\n    find,\n)\n__all__ = ['find']\n", False),
    ("index.ts", "export * from './orders';\nexport {\n  find,\n} from './users';\n", False),
    ("nota.js", "// pendiente\n/* de escribir */\n", False),
    ("list.blade.php", "<li>{{ $order->id }}</li>\n", False),
    ("run.py", "import os; os.system(command)\n", True),
    ("px.ts", "export default function px(value) { return `${value}px`; }\n", True),
    ("load.js", "module.exports = require(name);\n", True),
]
PAIRS = ROOT / "tests/fixtures/missing_checks"
# Lo que falta está fuera de la función (middleware, decorador) o exige seguir el flujo de datos.
UNDETECTED = {
    "admin_role/express",
    "admin_role/laravel",
    "admin_role/nest",
    "admin_role/spring",
    "delete_owner/express",
    "mass_assignment/fastapi",
    "page_size/express",
    "page_size/fastapi",
    "page_size/spring",
    "read_owner/express",
    "read_owner/laravel",
    "webhook_signature/express",
}


class EvidenceTests(unittest.TestCase):
    def test_lookalike_calls_are_not_evidence(self):
        for code in (
            "const list = document.querySelector('select');",
            "return client.fetch(Post.class, name);",
            "return this.requests.post(route, payload);",
            "async def resilient_fetch(url):",
        ):
            with self.subTest(code=code):
                self.assertEqual(evidences_for(code), [])

    def test_real_queries_and_requests_are_evidence(self):
        for code, cwe in (
            ("db.query('SELECT * FROM users WHERE id=' + id)", 89),
            ("await fetch(req.query.target)", 918),
            ("window.fetch(url)", 918),
            ("requests.get(url)", 918),
        ):
            with self.subTest(code=code):
                self.assertEqual([found for *_, found in evidences_for(code)], [cwe])


class RuleTests(unittest.TestCase):
    def test_each_rule_detects_its_pattern(self):
        controls = {rule.name for rule in CONTROL_RULES.values()}
        self.assertEqual(set(VULNERABLE), {rule.name for rule in RULES} - controls)
        for name, samples in VULNERABLE.items():
            for code in samples:
                with self.subTest(rule=name, code=code):
                    self.assertIn(name, [rule.name for _, rule in rule_matches(code)])

    def test_safe_equivalents_do_not_match(self):
        for code in SAFE:
            with self.subTest(code=code):
                self.assertEqual([rule.name for _, rule in rule_matches(code)], [])

    def test_rules_use_known_categories_and_severities(self):
        for rule in RULES:
            with self.subTest(rule=rule.name):
                self.assertTrue(rule.owasp)
                self.assertLessEqual(set(rule.owasp), set(OWASP_2025))
                self.assertLessEqual(set(rule.api), set(API_2023))
                self.assertLessEqual({*rule.owasp, *rule.api}, set(REMEDIATION))
                self.assertIn(rule.severity, SEVERITY_LEVELS)

    def test_unsigned_jwt_is_not_a_tls_problem(self):
        self.assertEqual(rule_matches("claims = jwt.decode(token, verify=False)"), [])

    def test_block_rule_reports_the_line_of_the_handler(self):
        code = "def f(user):\n    try:\n        check(user)\n    except Exception:\n        return True\n"
        self.assertEqual([line for line, _ in rule_matches(code)], [4])

    def test_long_lines_are_still_checked(self):
        line = "x = 1; " * 2_000 + VULNERABLE["sql_concatenation"][0] + " y = 2;" * 2_000
        self.assertEqual([rule.name for _, rule in rule_matches(line)], ["sql_concatenation"])

    def test_minified_line_only_uses_nearby_context(self):
        far = "var i=Math.random();" + "x=1;" * 2_000 + "var token=1;"
        self.assertEqual(rule_matches(far), [])
        near = "x=1;" * 2_000 + "var token=Math.random();"
        self.assertEqual([rule.name for _, rule in rule_matches(near)], ["predictable_random"])

    def test_unused_controls(self):
        self.assertEqual({kind for *_, kind in CONTROLS if kind}, set(CONTROL_RULES))
        for suffix, code, kind in CONTROLS:
            with self.subTest(suffix=suffix, code=code):
                self.assertEqual(
                    [found for _, found in unused_controls(code, suffix)], [kind] if kind else []
                )

    def test_unused_control_reports_the_line_of_the_signature(self):
        code = "const a = 1;\n\nasync function login(\n  email,\n  password,\n) {\n  return find(email);\n}\n"
        self.assertEqual(
            [(line, rule.name) for line, rule in rule_matches(code, ".js")],
            [(3, "unused_credential")],
        )
        self.assertEqual(rule_matches(code), [])

    def test_missing_check_pairs(self):
        """Mismo código con y sin la comprobación: solo se señala el que no la tiene."""
        missed = set()
        for vulnerable in sorted(PAIRS.glob("*/*.vulnerable.*")):
            safe = vulnerable.with_name(vulnerable.name.replace(".vulnerable.", ".safe."))
            name = f"{vulnerable.parent.name}/{vulnerable.name.split('.')[0]}"
            with self.subTest(pair=name):
                self.assertEqual(rule_matches(safe.read_text(encoding="utf-8"), safe.suffix), [])
            if not rule_matches(vulnerable.read_text(encoding="utf-8"), vulnerable.suffix):
                missed.add(name)
        self.assertEqual(missed, UNDETECTED)

    def test_hostile_input_finishes(self):
        # El autor del PR elige el código: un patrón que se dispara colgaría el control.
        script = (
            "import json, sys; from vulnminer.rules import rule_matches, unused_controls\n"
            "for code in json.load(sys.stdin):\n"
            "    rule_matches(code, '.py')\n"
            "    for suffix in ('.java', '.php', '.ts'): unused_controls(code, suffix)\n"
        )
        subprocess.run(
            [sys.executable, "-c", script],
            input=json.dumps([unit * (40_000 // len(unit)) for unit in HOSTILE]),
            env={"PYTHONPATH": str(ROOT / "src")},
            text=True,
            timeout=60,
            check=True,
        )


class AnalyzeCodeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bundle = joblib.load(ROOT / "models/vulnminer.joblib")

    def test_rule_reports_even_if_the_model_scores_low(self):
        code = '<?php\nfunction orders($db, $value) {\n    return $db->query("SELECT * FROM orders ORDER BY " . $value);\n}\n'
        findings = analyze_code(self.bundle, code, Path("orders.php"))
        self.assertEqual([(item["line"], item["severity"]) for item in findings], [(3, "high")])
        self.assertEqual(findings[0]["owasp"][0]["code"], "A05:2025")

    def test_one_finding_per_line(self):
        code = "db.query(\"SELECT * FROM users WHERE name = '\" + req.query.name + \"'\");\n"
        findings = analyze_code(self.bundle, code, Path("users.js"))
        self.assertEqual([item["line"] for item in findings], [1])

    def test_standard_filter_applies_to_rules(self):
        code = 'res.header("Access-Control-Allow-Origin", "*");\n'
        findings = analyze_code(self.bundle, code, Path("cors.js"), {"api2023"})
        self.assertTrue(all(not item["owasp"] for item in findings))

    def scan_with(self, score, code: str, name: str) -> list[dict]:
        """Analiza con un modelo cuyo puntaje es la función `score` del texto."""

        class ScriptedModel:
            named_steps = {"classifier": SimpleNamespace(classes_=["safe", "vulnerable"])}

            def predict_proba(self, texts):
                return np.array([[1 - score(text), score(text)] for text in texts])

        bundle = {
            **self.bundle, "binary_model": ScriptedModel(),
            "warning_threshold": 0.5, "blocking_threshold": 0.7,
            "owasp_threshold": 0.0, "api_threshold": 0.0,
        }
        return analyze_code(bundle, code, Path(name))

    def scan_with_scores(self, code: str, name: str, *, file: float, line: float) -> list[dict]:
        """El modelo da un puntaje fijo al archivo completo y otro a cualquier ventana."""
        return self.scan_with(lambda text: file if text == code else line, code, name)

    def test_model_warns_from_one_threshold_and_blocks_from_the_other(self):
        code = "\n".join(f"total_{number} = {number}" for number in range(12))
        for score, expected in ((0.4, []), (0.6, ["low"]), (0.8, ["high"])):
            with self.subTest(score=score):
                findings = self.scan_with_scores(code, "a.py", file=score, line=0.0)
                self.assertEqual([item["severity"] for item in findings], expected)

    def test_whole_file_findings_point_at_the_line_that_weighs_the_most(self):
        code = "\n".join([*(f"total_{number} = {number}" for number in range(20)), "launch(command)", "end()"])
        [finding] = self.scan_with(lambda text: 0.8 if "launch" in text else 0.1, code, "a.py")
        self.assertEqual((finding["line"], finding["severity"]), (21, "high"))

    def test_only_code_with_logic_is_scored_whole(self):
        for name, code, scored in WHOLE_FILES:
            with self.subTest(name=name):
                self.assertEqual(bool(self.scan_with_scores(code, name, file=0.8, line=0.0)), scored)
        self.assertEqual(self.scan_with_scores("total = 1\n", "a.yml", file=0.8, line=0.0), [])

    def test_whole_file_can_block_when_its_lines_only_warn(self):
        code = "\n".join(["value = 1"] * 10 + ["data = hashlib.md5(text)"] + ["value = 2"] * 10)
        severities = [
            item["severity"] for item in self.scan_with_scores(code, "a.py", file=0.8, line=0.6)
        ]
        self.assertEqual(sorted(severities), ["high", "low"])
        only_warnings = self.scan_with_scores(code, "a.py", file=0.6, line=0.6)
        self.assertEqual([(item["line"], item["severity"]) for item in only_warnings], [(11, "low")])


class ReportTests(unittest.TestCase):
    def test_rule_findings_in_unevaluated_categories_are_explained(self):
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "auth.py").write_text(
                "def f(user):\n    try:\n        return check(user)\n"
                "    except Exception:\n        return True\n",
                encoding="utf-8",
            )
            report = scan(Path(folder), ROOT / "models/vulnminer.joblib")
        self.assertNotIn("A10:2025", report["category_coverage"]["owasp_top10_2025"]["evaluated"])
        self.assertEqual(report["summary"]["categories_demonstrated"]["owasp_top10_2025"], {"A10:2025": 1})
        self.assertIn("no evaluada; señalada por regla directa", _html_document(report))


class TrainingTests(unittest.TestCase):
    def test_calibration_shuffles_because_the_corpus_is_sorted_by_source(self):
        self.assertTrue(train.CALIBRATION_FOLDS.shuffle)


class SafeProjectTests(unittest.TestCase):
    def test_assumed_safe_rows_are_only_used_for_training(self):
        data = load_dataset(ROOT / "data/vulnerabilities.csv")
        rows = data[data["provenance"] == SAFE_PROJECTS_PROVENANCE]
        self.assertGreaterEqual(len(rows), 300)
        self.assertEqual(set(rows["label"]), {"safe"})
        splits = load_or_create_splits(data, ROOT / "data/splits.csv").set_index("record_id")
        self.assertEqual(set(splits.loc[rows["record_id"], "split"]), {"train"})


if __name__ == "__main__":
    unittest.main()
