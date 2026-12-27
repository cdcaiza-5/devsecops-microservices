# Análisis de errores (SEMMA Assess)

Generado por `scripts/analyze_errors.py` a partir de `reports/assessment.json` y `reports/classification_errors.csv`.

## Resumen

| Métrica | Valor |
|---|---|
| Registros de prueba | 1534 |
| Exactitud | 0.8853 |
| F1 macro | 0.8847 |
| Recall vulnerable | 0.8908 |
| Errores | 176 |
| Falsos positivos | 86 |
| Falsos negativos | 90 |
| Tasa de error | 0.1147 |

## Errores por lenguaje

| Lenguaje | Soporte | F1 macro | FP | FN | Tasa de error |
|---|---|---|---|---|---|
| TypeScript | 3 | 0.2500 | 0 | 2 | 0.6667 |
| Configuration | 30 | 0.5928 | 5 | 7 | 0.4000 |
| Kotlin | 3 | 0.6667 | 0 | 1 | 0.3333 |
| Scala | 12 | 0.6571 | 3 | 1 | 0.3333 |
| JavaScript | 105 | 0.7199 | 15 | 13 | 0.2667 |
| C# | 17 | 0.7167 | 3 | 1 | 0.2353 |
| Ruby | 86 | 0.7669 | 13 | 7 | 0.2326 |
| PHP | 36 | 0.7500 | 6 | 2 | 0.2222 |
| Python | 406 | 0.8544 | 22 | 37 | 0.1453 |
| Go | 70 | 0.7486 | 9 | 1 | 0.1429 |
| Terraform | 41 | 0.7230 | 1 | 3 | 0.0976 |
| Java | 497 | 0.9577 | 7 | 14 | 0.0423 |
| C | 173 | 0.9809 | 2 | 1 | 0.0173 |
| C++ | 54 | 1.0000 | 0 | 0 | 0.0000 |
| Rust | 1 | 1.0000 | 0 | 0 | 0.0000 |

## Errores por procedencia

| Procedencia | Soporte | F1 macro | FP | FN | Tasa de error |
|---|---|---|---|---|---|
| Semgrep Community Rules | 715 | 0.7582 | 76 | 84 | 0.2238 |
| OWASP Benchmark Python 0.1 | 183 | 0.9411 | 6 | 4 | 0.0546 |
| Juliet Test Suite 1.3 | 227 | 0.9861 | 2 | 1 | 0.0132 |
| OWASP Benchmark Java 1.2 | 409 | 0.9927 | 2 | 1 | 0.0073 |

## CWE con más errores

| CWE | Errores | FP | FN |
|---|---|---|---|
| CWE-79 | 31 | 13 | 18 |
| CWE-89 | 26 | 13 | 13 |
| CWE-327 | 12 | 8 | 4 |
| CWE-611 | 10 | 3 | 7 |
| CWE-94 | 8 | 5 | 3 |
| CWE-78 | 8 | 4 | 4 |
| CWE-522 | 7 | 4 | 3 |
| CWE-614 | 7 | 6 | 1 |
| CWE-502 | 6 | 2 | 4 |
| CWE-22 | 6 | 4 | 2 |

## Ejemplos

### Falsos positivos

**BenchmarkTest02248** · Java · CWE-614 · probabilidad 0.5089

```
import java.io.IOException;
import javax.servlet.ServletException;
import javax.servlet.annotation.WebServlet;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
...
```

**semgrep:javascript/jsonwebtoken/security/audit/jwt-decode-without-verify.js:L19** · JavaScript · CWE-345 · probabilidad 0.5130

```
}
}

const ok2 = (token, key) => {
  const value = jwt.decode(token, key).param;
...
```

**BenchmarkTest00349** · Python · CWE-502 · probabilidad 0.5148

```
from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

...
```

**BenchmarkTest02581** · Java · CWE-79 · probabilidad 0.5155

```
import java.io.IOException;
import javax.servlet.ServletException;
import javax.servlet.annotation.WebServlet;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
...
```

### Falsos negativos

**semgrep:terraform/lang/security/eks-public-endpoint-enabled.tf:L11** · Terraform · CWE-200 · probabilidad 0.4957

```
}

}

resource "aws_eks_cluster" "example" {
...
```

**semgrep:python/django/security/injection/code/user-exec.py:L42** · Python · CWE-95 · probabilidad 0.4906

```
loop = asyncio.get_running_loop()
    await loop.run_in_executor(None, exec, code)

async def run_exec_by_event_loop(request):
    code = request.POST["code"]
...
```

**semgrep:ruby/lang/security/cookie-serialization.rb:L4** · Ruby · CWE-94 · probabilidad 0.4826

```
Rails.application.config.action_dispatch.cookies_serializer = :hybrid
  Rails.application.config.action_dispatch.cookies_serializer = :marshal
end

class Cookie_serialization
...
```

**semgrep:java/lang/security/audit/xxe/documentbuilderfactory-disallow-doctype-decl-false.java:L58** · Java · CWE-611 · probabilidad 0.4756

```
class BadDocumentBuilderFactory{
    public void BadXMLInputFactory() throws  ParserConfigurationException {
        DocumentBuilderFactory dbf = DocumentBuilderFactory.newInstance();
        dbf.setFeature("http://apache.org/xml/features/disallow-doctype-decl", false);
        //fix:documentbuilderfactory-disallow-doctype-decl-false
...
```


## Interpretación

Los falsos negativos concentran el riesgo operativo (vulnerabilidades no reportadas); los falsos positivos afectan la confianza y deben revisarse. La brecha entre OWASP Benchmark y Semgrep (0.98 vs 0.75 F1 macro en la ejecución de referencia) muestra que el rendimiento depende de la familia de datos; por eso se exige la validación externa.

Los falsos positivos y negativos se calcularon sobre la partición de prueba persistida en `data/splits.csv`; no se usaron para seleccionar hiperparámetros.
