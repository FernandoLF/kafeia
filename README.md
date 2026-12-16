# KaFeIA: sitio web

> Código, café e IA para que tu marca despierte. KaFeIA = Katherine + Fernando + IA.

```
frontend/   -> súbelo a tu hosting (HTML, CSS, JS, robots.txt, sitemap.xml)
backend/    -> API en Python (FastAPI): asistente con IA + formulario de contacto
build_pages.py -> regenera las 5 páginas (encabezado y pie compartidos)
```

## 1. Antes de publicar: reemplaza los datos de ejemplo
| Qué | Dónde |
|---|---|
| Número de WhatsApp | `frontend/js/main.js` → `KAFEIA_CONFIG.whatsapp` (ej. `50212345678`) |
| URL del backend | `frontend/js/main.js` → `KAFEIA_CONFIG.apiUrl` |
| Dominio | `build_pages.py` → `SITE_URL` |
| Enlace al catálogo de demos | `build_pages.py` → `DEMOS_URL` (vacío = las tarjetas piden el enlace por WhatsApp) |
| Correo y GitHub | `build_pages.py` (busca `hola@tudominio.com` y `https://github.com/`) |

Después de editar `build_pages.py`, ejecuta `python build_pages.py` para regenerar los HTML.

## 2. Probar en tu computadora
```bash
# Frontend (desde la carpeta frontend)
python -m http.server 5500        # abre http://localhost:5500

# Backend (desde la carpeta backend)
python -m venv venv && source venv/bin/activate   # en Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env              # y pega tu ANTHROPIC_API_KEY
uvicorn main:app --reload --port 8000
```

Si el backend no está activo, el asistente igual funciona: cambia a un **modo guiado** con preguntas fijas y al final envía al visitante a WhatsApp con su resumen listo.

## 3. Publicar
- **Frontend:** sube el contenido de `frontend/` a tu hosting (o a Netlify, Vercel o GitHub Pages).
- **Backend:** necesita un servicio que ejecute Python, como Render, Railway, Fly.io o un VPS.
  Comando de arranque: `uvicorn main:app --host 0.0.0.0 --port $PORT`.
  Configura las variables del `.env` en el panel del servicio y pon tu dominio en `ALLOWED_ORIGINS`.

## Pedidos de cotización
En **Servicios → «Prepara tu café»**, el botón **Pedir mi cotización** abre un formulario corto (nombre, negocio, WhatsApp, correo, país y una nota). Al enviarlo se abre WhatsApp con el pedido escrito y un **código de pedido** (`KF1.…`) que lleva lo elegido y los datos del cliente.

Ese código se pega en la **Mesa de documentos** (carpeta privada `documentos-clientes/mesa`, fuera de este repositorio), que arma la propuesta, la cotización, el contrato, el formulario de inicio y la entrega en PDF. No pasa por ningún servidor.

Si cambias un precio en `CAFE` (`frontend/js/main.js`), cámbialo también en `catalogo.js` de la Mesa.

## Seguridad y costos
- La clave de la IA vive solo en el backend. Nunca la pongas en el JS ni subas `.env` a GitHub.
- `RATE_LIMIT_PER_HOUR` limita los mensajes por visitante para controlar el gasto en tokens.
- Los contactos se guardan en `leads.csv`. Si configuras SMTP, también te llegan por correo.
