# Guía: cómo entregar los «regalos de la casa»

Los regalos que se desbloquean en el juego **Prepara tu café** (servicios → `#prepara`).
Cada uno toma entre 15 y 45 minutos. Al final hay una lista para revisar antes de entregar.

| Ingredientes | Regalo | Tiempo |
|---|---|---|
| 3 | 📍 Tu negocio en Google Maps | 30–45 min (más la verificación del cliente) |
| 4 | 💬 Chatbot de preguntas frecuentes | 1–2 h (se arma con el asistente de KaFeIA en modo guiado) |
| 5 | 📊 Estadísticas de tus visitas | 15 min |
| 6 | 🎁 1 mes de cambios gratis | — (cambios pequeños de texto, fotos y precios) |

---

## 📍 1. Tu negocio en Google Maps (Google Business Profile)

**Sirve tenga o no tenga ubicación el cliente.**
- Con local: se publica la dirección.
- Sin local (a domicilio o en línea): se crea con **área de servicio** y la dirección queda oculta.

### Antes de empezar, pídele al cliente
- Nombre exacto del negocio, tal como aparece en su rótulo o redes. **No** agregues palabras de más («Brío Gimnasio Mejor Precio Zona 10»): Google lo castiga.
- Dirección, o las zonas donde atiende; teléfono o WhatsApp; horario.
- 5 a 10 fotos: logo, fachada, interior, equipo y productos.
- Una cuenta de Google **suya**. Lo ideal es que el perfil sea del cliente y tú quedes como administrador; así, si un día dejan de trabajar juntos, el perfil sigue siendo de él.

### Pasos
1. Entra a **business.google.com** con la cuenta del cliente, o con la tuya si él te pide que lo hagas y después le transfieres la propiedad.
2. **Agregar tu empresa**: escribe el nombre y elige la **categoría principal**, por ejemplo «Gimnasio» o «Spa». Es lo que más pesa para aparecer en búsquedas.
3. «¿Quieres agregar una ubicación que los clientes puedan visitar?»:
   - **Sí** → escribe la dirección y ajusta el pin en el mapa.
   - **No** → elige las zonas o ciudades donde atiende.
4. Teléfono y **sitio web**: pon la URL del sitio que le hicimos.
5. **Verificación.** Google elige el método y puede ser cualquiera de estos:
   - llamada o SMS;
   - correo;
   - **video corto**: grabar la entrada, el interior y algo que demuestre que es el dueño, como abrir la caja o mostrar herramientas;
   - postal con código, que puede tardar unas 2 semanas.

   👉 Este paso lo suele hacer el cliente. Explícaselo y acompáñalo por videollamada.
6. Al verificarse, completa el perfil al 100 %:
   - horario y horario de días festivos;
   - descripción de hasta 750 caracteres, en palabras del cliente: qué hace, para quién y dónde;
   - fotos, con el logo como foto de perfil y la mejor foto como portada;
   - servicios o productos con precio, si lo quiere mostrar;
   - atributos como «parqueo», «Wi-Fi» o «acepta tarjeta»;
   - enlace de WhatsApp.
7. **Agrégate como administrador**: en el perfil, menú ⋮ → *Configuración del perfil* → *Personas y acceso* → *Agregar* → tu correo → rol **Administrador**. Los nombres del menú cambian a veces; busca «Personas y acceso».

### En el sitio web
- Botón **«Cómo llegar»** que abre Google Maps. Es lo más ligero y no choca con la CSP:
  `https://www.google.com/maps/dir/?api=1&destination=NOMBRE+DEL+NEGOCIO+CIUDAD`
- Si el cliente quiere el **mapa dentro del sitio** (iframe de Google), la CSP debe permitirlo: `frame-src https://www.google.com`.

### Para que le traiga clientes
- En el perfil, **«Pedir reseñas»** da un enlace corto. Que el cliente lo mande por WhatsApp a sus clientes contentos.
- Que el **nombre, la dirección y el teléfono** sean idénticos en el sitio, las redes y Google.
- Publicar una novedad o foto al mes. Esto puede ser parte del postre 🍰 *mantenimiento mensual*.

---

## 📊 2. Estadísticas de tus visitas

### Opción A (recomendada): Cloudflare Web Analytics
Es gratis, **no usa cookies** (no hace falta aviso de cookies) y es muy ligera.
1. Entra a **dash.cloudflare.com** → *Analytics & Logs* → **Web Analytics** → *Add a site*.
2. Si el sitio está en **Cloudflare Pages**: en el proyecto, *Metrics* → **Enable Web Analytics**. Listo, se agrega solo.
3. Si está en otro hosting: Cloudflare te da un `<script>` corto. Pégalo antes de `</body>` en todas las páginas.
4. **CSP:** si el sitio tiene CSP como nuestras demos, agrega:
   - `script-src https://static.cloudflareinsights.com`
   - `connect-src https://cloudflareinsights.com`
5. Muestra visitas, páginas más vistas, países, de dónde llegan (Google, Instagram…) y dispositivos.
6. Para el cliente: cada mes le mandas una captura o un resumen corto. Puede ser parte del postre 🍰.

### Opción B: Google Analytics 4
Es más completa, pero **usa cookies**: si el cliente vende a Europa o EE. UU., agrega un aviso de cookies.
1. **analytics.google.com** → *Crear cuenta* → *Propiedad*, con zona horaria de Guatemala y moneda GTQ.
2. *Flujo de datos* → **Web** → URL del sitio → copia la etiqueta `gtag.js`, con el código `G-XXXXXXX`.
3. Pégala en el `<head>` de todas las páginas.
4. **CSP:**
   - `script-src https://www.googletagmanager.com`
   - `connect-src https://*.google-analytics.com https://*.analytics.google.com`
5. Da acceso al cliente: *Administrar* → *Gestión de acceso a la cuenta* → *Agregar usuario* → su correo → rol **Lector**.
6. Revisa en *Informes en tiempo real* que se registre tu propia visita.

---

## 💬 3. Chatbot de preguntas frecuentes

Es el **asistente de KaFeIA en modo guiado** (sin IA): preguntas y respuestas fijas que el cliente aprueba.
1. Pídele al cliente sus 8–12 preguntas más comunes y sus respuestas, por ejemplo horarios, precios, parqueo o cómo reservar.
2. Arma los botones de respuesta rápida y el cierre «¿Quieres que te atendamos por WhatsApp?» con un resumen listo.
3. Si después quiere que responda cualquier pregunta, eso ya es el ingrediente 🤖 *Asistente con IA*.

---

## ✅ Antes de entregar
- [ ] Perfil de Google **verificado**, completo y con el cliente como **propietario**; tú como administrador.
- [ ] Botón «Cómo llegar» probado en el celular.
- [ ] Estadísticas registrando visitas; el cliente tiene acceso o recibirá su resumen.
- [ ] CSP actualizada si se agregó algún script externo, y el sitio sigue sin errores en la consola.
- [ ] Explicarle al cliente en 5 minutos qué recibió de regalo, porque un regalo que no se nota no se valora.
