# Análisis de errores (SEMMA Assess)

Generado por `scripts/analyze_errors.py` a partir de `reports/assessment.json` y `reports/classification_errors.csv`.

## Resumen

| Métrica | Valor |
|---|---|
| Registros de prueba | 1534 |
| Exactitud | 0.8272 |
| F1 macro | 0.8259 |
| Recall vulnerable | 0.8519 |
| Errores | 265 |
| Falsos positivos | 143 |
| Falsos negativos | 122 |
| Tasa de error | 0.1728 |

## Errores por lenguaje

| Lenguaje | Soporte | F1 macro | FP | FN | Tasa de error |
|---|---|---|---|---|---|
| TypeScript | 3 | 0.2500 | 0 | 2 | 0.6667 |
| Configuration | 30 | 0.5694 | 7 | 5 | 0.4000 |
| JavaScript | 105 | 0.6081 | 21 | 18 | 0.3714 |
| Ruby | 86 | 0.6742 | 14 | 14 | 0.3256 |
| Go | 70 | 0.6064 | 10 | 9 | 0.2714 |
| PHP | 36 | 0.7243 | 6 | 3 | 0.2500 |
| Scala | 12 | 0.7333 | 3 | 0 | 0.2500 |
| Python | 406 | 0.7918 | 42 | 42 | 0.2069 |
| Terraform | 41 | 0.5632 | 2 | 5 | 0.1707 |
| C# | 17 | 0.8583 | 2 | 0 | 0.1176 |
| Java | 497 | 0.8950 | 32 | 20 | 0.1046 |
| C | 173 | 0.9490 | 4 | 4 | 0.0462 |
| C++ | 54 | 1.0000 | 0 | 0 | 0.0000 |
| Kotlin | 3 | 1.0000 | 0 | 0 | 0.0000 |
| Rust | 1 | 1.0000 | 0 | 0 | 0.0000 |

## Errores por procedencia

| Procedencia | Soporte | F1 macro | FP | FN | Tasa de error |
|---|---|---|---|---|---|
| Semgrep Community Rules | 715 | 0.6953 | 96 | 106 | 0.2825 |
| OWASP Benchmark Python 0.1 | 183 | 0.8458 | 20 | 7 | 0.1475 |
| OWASP Benchmark Java 1.2 | 409 | 0.9311 | 23 | 5 | 0.0685 |
| Juliet Test Suite 1.3 | 227 | 0.9629 | 4 | 4 | 0.0352 |

## CWE con más errores

| CWE | Errores | FP | FN |
|---|---|---|---|
| CWE-79 | 43 | 18 | 25 |
| CWE-89 | 26 | 14 | 12 |
| CWE-22 | 19 | 15 | 4 |
| CWE-327 | 18 | 10 | 8 |
| CWE-611 | 14 | 6 | 8 |
| CWE-328 | 13 | 6 | 7 |
| CWE-601 | 12 | 3 | 9 |
| CWE-94 | 11 | 6 | 5 |
| CWE-614 | 11 | 9 | 2 |
| CWE-78 | 10 | 7 | 3 |

## Ejemplos

### Falsos positivos

**BenchmarkTest01745** · Java · CWE-22 · probabilidad 0.5000

```
import java.io.IOException;
import javax.servlet.ServletException;
import javax.servlet.annotation.WebServlet;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
...
```

**BenchmarkTest00416** · Python · CWE-614 · probabilidad 0.5003

```
from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

...
```

**semgrep:ruby/lang/security/dangerous-open3-pipeline.rb:L4** · Ruby · CWE-94 · probabilidad 0.5037

```
require 'open3'

fname = "/usr/share/man/man1/ruby.1.gz"
p Open3.pipeline(["zcat", fname], "nroff -man", "less")

...
```

**semgrep:problem-based-packs/insecure-transport/ruby-stdlib/net-telnet-request.rb:L33** · Ruby · CWE-319 · probabilidad 0.5047

```
p s.cmd("echo hello")
end

def ok1
  Net::SSH.start("host", "user", password: "REDACTED") do |ssh|
...
```

### Falsos negativos

**semgrep:ruby/aws-lambda/security/tainted-deserialization.rb:L4** · Ruby · CWE-502 · probabilidad 0.4978

```
def handler(event:, context:)
	foobar = event['smth']

    obj1 = Marshal.load(foobar)

...
```

**semgrep:javascript/puppeteer/security/audit/puppeteer-exposed-chrome-devtools.js:L13** · JavaScript · CWE-94 · probabilidad 0.4970

```
})();

(async () => {
  var port = 9222;
  const browser = await puppeteer.launch({args:[`--remote-debugging-port=${port}`,'--somethin-else']});
...
```

**semgrep:javascript/browser/security/dom-based-xss.js:L1** · JavaScript · CWE-79 · probabilidad 0.4964

```
document.write("<OPTION value=1>"+document.location.href.substring(document.location.href.indexOf("default=")+8)+"</OPTION>");
```

**BenchmarkTest00141** · Python · CWE-328 · probabilidad 0.4954

```
from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

...
```


## Interpretación

Los falsos negativos concentran el riesgo operativo (vulnerabilidades no reportadas); los falsos positivos afectan la confianza y deben revisarse. El F1 macro va de 0.70 en Semgrep Community Rules a 0.96 en Juliet Test Suite 1.3. El rendimiento depende de la familia de datos; por eso se mide también sobre código real y proyectos externos.

Los falsos positivos y negativos se calcularon sobre la partición de prueba persistida en `data/splits.csv`; no se usaron para seleccionar hiperparámetros.
