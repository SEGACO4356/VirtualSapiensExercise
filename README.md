# Virtual Sapiens - Technical Exercise

Este proyecto implementa una API REST con FastAPI que genera resúmenes de texto, junto con un cliente TypeScript.

## 📁 Estructura del Proyecto

```
VirtualSapiens/
├── main.py              # Aplicación FastAPI con endpoint /summaries
├── middleware.py        # Middleware personalizado para logging
├── test_main.py         # Tests con pytest
├── summaryClient.ts     # Cliente TypeScript tipado
├── requirements.txt     # Dependencias Python
├── tsconfig.json        # Configuración TypeScript
├── package.json         # Configuración Node.js
└── README.md           # Este archivo
```

## 🚀 Instalación y Ejecución

### Backend (Python/FastAPI)

```bash
# 1. Crear entorno virtual (recomendado)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# o: venv\Scripts\activate  # Windows

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Ejecutar el servidor
python main.py
# o: uvicorn main:app --reload

# El servidor estará disponible en http://localhost:8000
```

### Ejecutar Tests

```bash
# Tests básicos
pytest test_main.py -v

# Tests con cobertura
pytest test_main.py -v --cov=main --cov-report=html
```

### Cliente TypeScript

```bash
# Instalar dependencias TypeScript
npm install

# Compilar TypeScript
npx tsc

# El archivo compilado estará en dist/summaryClient.js
```

## 📚 Documentación de la API

Una vez el servidor está corriendo, puedes acceder a:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Endpoint: POST /summaries

**Request:**
```json
{
  "text": "Este es un texto de ejemplo con muchas palabras para probar el endpoint"
}
```

**Response:**
```json
{
  "summary": "Este es un texto de ejemplo con muchas palabras para",
  "timestamp": "2024-01-15T14:30:00.123456+00:00",
  "word_count": 10
}
```

### Probar con cURL

```bash
curl -X POST http://localhost:8000/summaries \
  -H "Content-Type: application/json" \
  -d '{"text": "one two three four five six seven eight nine ten eleven twelve"}'
```

## 🔍 Explicación Detallada

### Middleware (middleware.py)

El middleware intercepta cada request HTTP y registra:
- **Path**: La ruta del endpoint (ej: `/summaries`)
- **Tiempo de ejecución**: Cuántos milisegundos tomó procesar la request
- **Status code**: El código de respuesta HTTP (200, 404, 500, etc.)

```
Flujo: Cliente → [Middleware ANTES] → [Endpoint] → [Middleware DESPUÉS] → Cliente
```

### Endpoint /summaries (main.py)

El procesamiento del texto sigue estos pasos:
1. Recibe JSON y valida con Pydantic
2. Extrae el campo `text`
3. Divide en palabras con `split()` (maneja múltiples espacios)
4. Toma las primeras 10 palabras con `[:10]`
5. Une las palabras con `" ".join()`
6. Genera timestamp UTC con `datetime.now(timezone.utc)`
7. Cuenta las palabras y devuelve la respuesta

### Tests (test_main.py)

Los tests usan el patrón **AAA (Arrange-Act-Assert)**:
- **Arrange**: Preparar datos de prueba
- **Act**: Ejecutar la acción
- **Assert**: Verificar resultados

Tests principales:
- `test_summary_returns_exactly_10_words_when_input_has_more`
- `test_timestamp_field_is_present`

### Cliente TypeScript (summaryClient.ts)

Beneficios de los tipos:
- Autocompletado en el IDE
- Errores detectados en compilación
- Documentación implícita
- Refactoring seguro

## 🏭 Mejoras para Producción

Si este código fuera parte de un sistema de producción, consideraría:

1. **Rate Limiting**: Limitar requests por IP/usuario para prevenir abuso
2. **Validación de entrada**: Limitar longitud máxima del texto
3. **Caching**: Cache de resultados para textos idénticos
4. **Logging estructurado**: JSON logs para mejor análisis
5. **Métricas**: Prometheus/Grafana para monitoreo
6. **Tests de carga**: Verificar rendimiento bajo estrés
7. **CI/CD**: Pipeline automatizado de tests y deploy
8. **Documentación OpenAPI**: Tipos más específicos y ejemplos

## 🎥 Para el Loom

### Puntos a cubrir:

1. **Middleware**: Explicar el flujo de `call_next` y cómo mide el tiempo
2. **Endpoint**: Mostrar paso a paso cómo se procesa el texto
3. **Tests**: Explicar el patrón AAA y por qué cada test es importante
4. **Live Edit**: Agregar `word_count` al response (ya incluido)
5. **TypeScript**: Mostrar cómo los tipos previenen errores

## 📄 Licencia

MIT
# VirtualSapiensExercise
