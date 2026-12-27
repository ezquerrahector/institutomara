# Genera las páginas legales del sitio (aviso de privacidad, términos y reembolsos).
import os
D=os.path.join(os.path.dirname(__file__),'..','sitio-web','legal')
FECHA='29 de septiembre de 2026'
BASE='''<!DOCTYPE html>
<html lang="es-MX"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo} · Instituto Mara</title><meta name="description" content="{desc}">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
:root{{--morado:#1F3560;--tinta:#0B1220;--lavanda:#E9EDF4;--texto:#1F2937;--gris:#6B7280;--linea:#E1E5EC}}
*{{box-sizing:border-box}}body{{margin:0;font-family:Inter,-apple-system,Segoe UI,Arial,sans-serif;color:var(--texto);background:#fff;font-size:17px;line-height:1.7}}
header{{background:var(--tinta);color:#fff;padding:18px 16px}}header a{{color:#fff;text-decoration:none;font-weight:800}}
main{{max-width:820px;margin:0 auto;padding:32px 16px 64px}}h1{{color:var(--tinta);font-size:1.9rem;line-height:1.25;margin:0 0 6px}}
h2{{color:var(--morado);font-size:1.15rem;margin:32px 0 8px}}.fecha{{color:var(--gris);font-size:.9rem;margin-bottom:24px}}
.caja{{background:var(--lavanda);border-radius:14px;padding:16px 18px;margin:18px 0}}ul{{padding-left:22px}}li{{margin:4px 0}}
a{{color:var(--morado)}}nav.legal{{margin-top:40px;padding-top:16px;border-top:1px solid var(--linea);font-size:.95rem}}nav.legal a{{margin-right:16px}}
table{{border-collapse:collapse;width:100%;font-size:.95rem}}td,th{{border:1px solid var(--linea);padding:8px;text-align:left;vertical-align:top}}
</style></head><body>
<header><a href="../index.html" aria-label="Instituto Mara, inicio"><svg viewBox="0 0 396 120" class="logo-mara" aria-hidden="true" style="height:30px;width:auto;display:block"><path fill="#F1ECE2" d="M10 104V16L56 62V88L30 62V104Z"/><path fill="#E8833A" d="M110 104V16L64 62V88L90 62V104Z"/><path fill="#F1ECE2" d="M139.8 31.5V16.7H142.7V31.5ZM161.5 31.5V16.7H164.3L171.1 25.1Q171.3 25.3 171.5 25.6Q171.7 25.9 172 26.2Q172.2 26.4 172.3 26.6H172.4Q172.4 26.3 172.4 25.9Q172.4 25.5 172.4 25.1V16.7H175.2V31.5H172.5L165.6 23Q165.3 22.7 164.9 22.2Q164.6 21.7 164.4 21.5H164.3Q164.3 21.8 164.3 22.2Q164.3 22.6 164.3 23.1V31.5ZM200 31.8Q198.7 31.8 197.4 31.5Q196.2 31.3 195.3 30.7Q194.3 30.1 193.8 29.3Q193.3 28.4 193.3 27.1Q193.3 27 193.3 26.9Q193.3 26.8 193.3 26.7H196.2Q196.2 26.8 196.2 26.9Q196.2 27 196.2 27.1Q196.2 27.8 196.7 28.3Q197.1 28.8 198 29Q198.9 29.3 200.1 29.3Q200.7 29.3 201.3 29.2Q201.9 29.1 202.4 29Q202.8 28.9 203.1 28.6Q203.5 28.4 203.6 28.1Q203.8 27.9 203.8 27.5Q203.8 26.9 203.4 26.5Q202.9 26.1 202.2 25.9Q201.5 25.6 200.6 25.4Q199.7 25.2 198.7 25Q197.8 24.8 196.9 24.5Q195.9 24.1 195.2 23.6Q194.5 23.2 194.1 22.4Q193.7 21.7 193.7 20.6Q193.7 19.6 194.1 18.8Q194.6 18 195.4 17.5Q196.3 17 197.5 16.7Q198.7 16.5 200.1 16.5Q201.5 16.5 202.6 16.8Q203.8 17 204.6 17.6Q205.5 18.1 205.9 18.9Q206.3 19.7 206.3 20.8V21H203.4V20.8Q203.4 20.2 203 19.8Q202.6 19.4 201.9 19.2Q201.1 19 200.1 19Q199 19 198.2 19.1Q197.4 19.3 197 19.7Q196.7 20 196.7 20.5Q196.7 21 197.1 21.4Q197.5 21.7 198.2 22Q198.9 22.2 199.8 22.4Q200.8 22.6 201.7 22.8Q202.7 23 203.6 23.3Q204.5 23.7 205.2 24.2Q205.9 24.6 206.4 25.4Q206.8 26.1 206.8 27.1Q206.8 28.8 205.9 29.8Q205.1 30.8 203.5 31.3Q202 31.8 200 31.8ZM228.9 31.5V19.3H223.6V16.7H237.1V19.3H231.8V31.5ZM254.6 31.5V16.7H257.6V31.5ZM280.4 31.5V19.3H275.1V16.7H288.6V19.3H283.3V31.5ZM312.9 31.8Q310.7 31.8 309.1 31.1Q307.6 30.4 306.8 29Q306 27.6 306 25.6V16.7H309V25.5Q309 27.3 310 28.3Q311 29.3 312.9 29.3Q314.7 29.3 315.8 28.3Q316.8 27.3 316.8 25.5V16.7H319.7V25.6Q319.7 27.6 318.9 29Q318.1 30.4 316.6 31.1Q315.1 31.8 312.9 31.8ZM342.4 31.5V19.3H337.1V16.7H350.7V19.3H345.4V31.5ZM375.6 31.8Q373.1 31.8 371.3 30.9Q369.5 30.1 368.5 28.4Q367.5 26.7 367.5 24.1Q367.5 21.6 368.5 19.9Q369.5 18.2 371.3 17.3Q373.1 16.5 375.6 16.5Q378.2 16.5 380 17.3Q381.8 18.2 382.8 19.9Q383.7 21.6 383.7 24.1Q383.7 26.7 382.8 28.4Q381.8 30.1 380 30.9Q378.2 31.8 375.6 31.8ZM375.6 29.3Q376.8 29.3 377.8 29Q378.7 28.6 379.4 28Q380 27.4 380.4 26.5Q380.7 25.6 380.7 24.4V23.9Q380.7 22.7 380.4 21.7Q380 20.8 379.4 20.2Q378.7 19.6 377.8 19.3Q376.8 19 375.6 19Q374.4 19 373.5 19.3Q372.6 19.6 371.9 20.2Q371.3 20.8 370.9 21.7Q370.6 22.7 370.6 23.9V24.4Q370.6 25.6 370.9 26.5Q371.3 27.4 371.9 28Q372.6 28.6 373.5 29Q374.4 29.3 375.6 29.3ZM141.9 104V53.2H160.3L168.4 78.1Q168.8 79.4 169.4 81.4Q169.9 83.4 170.5 85.5Q171.1 87.5 171.5 89.1H172.1Q172.4 87.7 172.9 85.8Q173.4 83.9 174 81.9Q174.6 79.8 175.1 78.1L183.1 53.2H201.1V104H189.2V78.8Q189.2 76.1 189.3 73.3Q189.3 70.5 189.4 68.2Q189.5 65.9 189.5 65H188.9Q188.7 66 188.1 68Q187.5 70 186.9 72.2Q186.3 74.4 185.8 76L176.5 104H165.9L156.6 76.1Q156.1 74.5 155.5 72.4Q154.9 70.4 154.4 68.4Q153.9 66.4 153.5 65H152.9Q153 66.6 153.1 69Q153.1 71.4 153.2 74Q153.3 76.5 153.3 78.8V104ZM208.8 104 230.1 53.2H244.4L265.7 104H252.7L248.9 94.5H225L221.2 104ZM228.7 85.1H245.3L240.6 73.2Q240.3 72.4 239.8 71.1Q239.4 69.9 238.9 68.5Q238.4 67 237.9 65.7Q237.5 64.3 237.2 63.5H236.7Q236.3 64.9 235.6 66.8Q235 68.6 234.4 70.4Q233.7 72.1 233.3 73.2ZM273.4 104V53.2H305.8Q311.4 53.2 315.1 55.3Q318.8 57.4 320.6 61Q322.4 64.6 322.4 69.2Q322.4 74 320.2 77.9Q317.9 81.7 313.6 83.8L324 104H310.6L301.7 85.9H285.5V104ZM285.5 76.5H303.4Q306.6 76.5 308.3 74.6Q310.1 72.7 310.1 69.4Q310.1 67.3 309.3 65.8Q308.5 64.3 307 63.5Q305.5 62.7 303.4 62.7H285.5ZM328.2 104 349.5 53.2H363.8L385.1 104H372.1L368.3 94.5H344.4L340.6 104ZM348 85.1H364.6L360 73.2Q359.7 72.4 359.2 71.1Q358.7 69.9 358.3 68.5Q357.8 67 357.3 65.7Q356.9 64.3 356.6 63.5H356.1Q355.6 64.9 355 66.8Q354.3 68.6 353.7 70.4Q353.1 72.1 352.7 73.2Z"/></svg></a></header>
<main><h1>{titulo}</h1><div class="fecha">Última actualización: {fecha}</div>
{cuerpo}
<nav class="legal"><a href="privacidad.html">Aviso de privacidad</a><a href="terminos.html">Términos y condiciones</a><a href="reembolsos.html">Política de reembolsos</a><a href="../index.html">Volver al sitio</a></nav>
</main></body></html>'''

PRIV='''<p>Este aviso explica qué datos personales recabamos en Instituto Mara, para qué los usamos y cómo puedes ejercer tus derechos, conforme a la Ley Federal de Protección de Datos Personales en Posesión de los Particulares (DOF, 20 de marzo de 2025).</p>
<h2>1. Quién es responsable de tus datos</h2>
<p><strong>Instituto Mara</strong>, escuela que presta sus servicios 100 % en línea desde México. Contacto para temas de privacidad: <a href="mailto:contacto@institutomara.com">contacto@institutomara.com</a> · WhatsApp <a href="https://wa.me/528120282120">81 2028 2120</a>.</p>
<h2>2. Qué datos recabamos</h2>
<ul>
<li><strong>Identificación y contacto:</strong> nombre, nombre para tu constancia, correo electrónico y, si nos lo das, número de WhatsApp.</li>
<li><strong>Cuenta:</strong> contraseña (se guarda cifrada; nadie en Instituto Mara puede verla) o, si entras con Google, tu nombre, correo y foto de perfil de Google.</li>
<li><strong>Estudio:</strong> cursos inscritos, avance, resultados de evaluaciones, respuestas a ejercicios y reflexiones que escribas en la plataforma, constancias emitidas y fecha de último acceso.</li>
<li><strong>Pago:</strong> monto, curso, fecha, estado y número de operación. <strong>No recibimos ni guardamos datos de tu tarjeta ni de tu cuenta bancaria</strong>: los captura y procesa directamente Mercado Pago.</li>
<li><strong>Facturación</strong> (solo si pides factura): RFC, nombre o razón social, régimen fiscal, código postal y uso del CFDI.</li>
</ul>
<p><strong>Datos sensibles.</strong> No te pedimos datos sensibles (salud, creencias, origen, preferencias, etc.). Algunos cursos incluyen reflexiones escritas; te pedimos no escribir en ellas datos sensibles tuyos ni de otras personas. Los casos que se usan en los cursos son ficticios.</p>
<h2>3. Para qué usamos tus datos</h2>
<p><strong>Finalidades necesarias</strong> (sin ellas no podemos darte el servicio):</p>
<ul><li>Crear y administrar tu cuenta y darte acceso a los cursos que compraste.</li><li>Registrar tu avance y calificaciones y emitir tu constancia con folio y código QR verificable.</li><li>Procesar pagos, cupones, reembolsos y facturas.</li><li>Enviarte avisos sobre tu cuenta, tus pagos y tu curso (confirmación de correo, recuperación de contraseña, recordatorios de avance).</li><li>Atender tus dudas y solicitudes.</li></ul>
<p><strong>Finalidades adicionales</strong> (puedes negarte sin perder el servicio):</p>
<ul><li>Enviarte información de cursos nuevos, promociones y cupones.</li><li>Pedirte tu opinión o reseña de un curso y publicarla con tu nombre de pila, solo si tú la escribes y aceptas publicarla.</li><li>Elaborar estadísticas generales sin identificarte, para mejorar los cursos.</li></ul>
<p>Para negarte a las finalidades adicionales escribe a <a href="mailto:contacto@institutomara.com">contacto@institutomara.com</a> con el asunto «No publicidad». Cada correo promocional incluye además la opción de darte de baja.</p>
<h2>4. Con quién compartimos tus datos</h2>
<p>Usamos proveedores que tratan tus datos solo por encargo nuestro y para prestar el servicio:</p>
<table><tr><th>Proveedor</th><th>Para qué</th></tr>
<tr><td>Supabase (servidores en la nube, EE. UU.)</td><td>Guardar tu cuenta, avance, pagos y constancias</td></tr>
<tr><td>Mercado Pago</td><td>Procesar tu pago</td></tr>
<tr><td>Brevo y Zoho</td><td>Enviar y recibir correos</td></tr>
<tr><td>Google</td><td>Inicio de sesión con Google, si lo eliges</td></tr>
<tr><td>GitHub Pages y Cloudflare</td><td>Publicar el sitio y la plataforma</td></tr></table>
<p>No vendemos ni rentamos tus datos. Solo los compartiríamos con autoridades cuando una ley o una orden de autoridad competente lo exija.</p>
<h2>5. Tus derechos ARCO y cómo ejercerlos</h2>
<p>Puedes <strong>acceder</strong> a tus datos, <strong>rectificarlos</strong>, <strong>cancelarlos</strong> u <strong>oponerte</strong> a su uso, así como revocar tu consentimiento. Envía un correo a <a href="mailto:contacto@institutomara.com">contacto@institutomara.com</a> con: tu nombre, el correo de tu cuenta, qué derecho quieres ejercer y sobre qué datos, y una forma de acreditar tu identidad (por ejemplo, escribir desde el correo registrado). Te respondemos en un máximo de 20 días hábiles y, si procede, lo aplicamos dentro de los 15 días hábiles siguientes.</p>
<p>Cancelar tu cuenta borra tu acceso y tus datos de estudio; conservamos solo lo que la ley nos obliga (por ejemplo, datos fiscales de pagos facturados) y el folio de las constancias ya emitidas para que sigan siendo verificables.</p>
<h2>6. Cookies y almacenamiento en tu navegador</h2>
<p>La plataforma guarda en tu navegador tu sesión y preferencias (almacenamiento local) para que no tengas que entrar cada vez. No usamos cookies de publicidad de terceros. Puedes borrar estos datos desde la configuración de tu navegador; tendrás que volver a iniciar sesión.</p>
<h2>7. Seguridad</h2>
<p>Usamos conexiones cifradas (https), contraseñas cifradas, acceso restringido a la información y el cobro se realiza en la plataforma segura de Mercado Pago.</p>
<h2>8. Cambios a este aviso</h2>
<p>Publicaremos cualquier cambio en esta misma página, con su fecha de actualización, y te avisaremos por correo si el cambio es importante.</p>
<div class="caja">Si consideras que tu derecho a la protección de datos fue vulnerado, puedes acudir a la autoridad competente en la materia, que conforme a la ley vigente es la Secretaría Anticorrupción y Buen Gobierno.</div>'''

TERM='''<p>Al crear una cuenta o inscribirte a un curso de <strong>Instituto Mara</strong> aceptas estos términos. Instituto Mara presta sus servicios 100 % en línea desde México. Contacto: <a href="mailto:contacto@institutomara.com">contacto@institutomara.com</a> · WhatsApp 81 2028 2120.</p>
<h2>1. Qué ofrecemos</h2>
<p>Cursos y diplomados de capacitación <strong>libres</strong>, 100% en línea, con lecciones, ejercicios interactivos, evaluaciones y una <strong>constancia de Instituto Mara</strong> con folio y código QR al terminar.</p>
<div class="caja"><strong>Validez.</strong> Son cursos libres de formación para el trabajo. <strong>No cuentan con Reconocimiento de Validez Oficial de Estudios (RVOE) de la SEP</strong> ni con registro ante el CONOCER. La constancia acredita la capacitación y las horas cursadas; no es un certificado, título ni grado académico. Los diplomados de psicología y salud no habilitan para ejercer la psicoterapia ni para diagnosticar; los de temas legales, laborales o fiscales no sustituyen la asesoría de un profesional.</div>
<h2>2. Tu cuenta</h2>
<ul><li>Debes dar datos verdaderos y ser mayor de edad, o inscribirte con autorización de tu madre, padre o tutor.</li><li>Tu cuenta es personal: no la compartas ni revendas el acceso. Podemos suspender cuentas usadas por varias personas.</li><li>Cuida tu contraseña; eres responsable de lo que se haga con tu cuenta.</li></ul>
<h2>3. Precios, pagos y facturas</h2>
<ul><li>Los precios se muestran en pesos mexicanos e incluyen impuestos. El precio que aplica es el que aparece al momento de pagar.</li><li>El pago se procesa con Mercado Pago (tarjeta, meses sin intereses según tu banco, SPEI o efectivo en tiendas). Con tarjeta o SPEI el acceso se abre el mismo día; con efectivo, cuando la tienda reporta el pago, normalmente en 24 horas.</li><li>Si necesitas factura, solicítala con tu constancia de situación fiscal dentro del mismo mes del pago.</li><li>Los cupones tienen las condiciones que se indiquen en cada uno (vigencia, cursos y usos).</li></ul>
<h2>4. Acceso</h2>
<p>Tienes acceso a cada curso durante <strong>12 meses</strong> a partir de tu inscripción. Podemos actualizar y mejorar el contenido; conservarás el avance que ya tengas.</p>
<h2>5. Constancias</h2>
<p>La constancia se emite al completar todas las lecciones y aprobar las evaluaciones requeridas. Cualquier persona puede verificarla en <a href="https://institutomara.com/verificar.html">institutomara.com/verificar.html</a> con su folio o código QR. Emitirla con datos falsos o alterarla es motivo de cancelación.</p>
<h2>6. Propiedad intelectual</h2>
<p>El contenido de los cursos (textos, ejercicios, plantillas, imágenes y cuadernos) es de Instituto Mara o se usa con permiso. Puedes usar las plantillas en tu trabajo, pero no copiar, revender ni publicar los cursos.</p>
<h2>7. Uso aceptable</h2>
<p>No uses la plataforma para molestar a otras personas, subir contenido ilegal, intentar vulnerar su seguridad ni automatizar el acceso. Podemos suspender cuentas que lo hagan.</p>
<h2>8. Reembolsos</h2>
<p>Consulta la <a href="reembolsos.html">Política de reembolsos</a>.</p>
<h2>9. Responsabilidad</h2>
<p>Hacemos nuestro mejor esfuerzo para que la información sea correcta y esté actualizada, pero las leyes, normas y tasas cambian: verifica siempre la versión vigente en las fuentes oficiales antes de aplicarla. No garantizamos resultados específicos (empleo, ventas, aprobación de trámites). La plataforma puede tener interrupciones breves por mantenimiento.</p>
<h2>10. Cambios, dudas y quejas</h2>
<p>Publicaremos los cambios a estos términos en esta página. Para cualquier duda o queja escríbenos; buscaremos resolverla en un máximo de 5 días hábiles. También puedes acudir a la Procuraduría Federal del Consumidor (Profeco). Estos términos se rigen por las leyes de México.</p>'''

REEM='''<p>Queremos que el curso te sirva. Si no es para ti, te devolvemos tu dinero en estos casos:</p>
<div class="caja"><strong>Garantía de 7 días.</strong> Si dentro de los primeros <strong>7 días naturales</strong> desde tu pago y <strong>antes de completar el segundo módulo</strong> del curso decides que no es para ti, te devolvemos el <strong>100% de tu pago</strong>. No te pediremos explicaciones.</div>
<h2>Cómo pedirlo</h2>
<p>Escríbenos por WhatsApp al <a href="https://wa.me/528120282120">81 2028 2120</a> o a <a href="mailto:contacto@institutomara.com">contacto@institutomara.com</a> desde el correo de tu cuenta, con el nombre del curso. Al aprobar el reembolso se retira tu acceso a ese curso.</p>
<h2>Cómo y cuándo recibes tu dinero</h2>
<ul><li>Se devuelve por el mismo medio de pago, a través de Mercado Pago.</li><li>Lo solicitamos dentro de los 5 días hábiles siguientes a tu petición. El tiempo en que se refleja depende de tu banco (en tarjeta suele tardar de 5 a 10 días hábiles). Los pagos en efectivo se devuelven a una cuenta de Mercado Pago o por transferencia a la cuenta que nos indiques a tu nombre.</li></ul>
<h2>Casos que no aplican</h2>
<ul><li>Cursos obtenidos con un cupón del 100%.</li><li>Cuando ya pasaron los 7 días o ya completaste el segundo módulo, salvo que el curso tenga una falla que no podamos corregir; en ese caso te devolvemos tu dinero o te damos otro curso, como prefieras.</li><li>Cuentas suspendidas por compartir el acceso o por mal uso.</li></ul>
<h2>Cobros duplicados o errores</h2>
<p>Si se te cobró dos veces o un monto equivocado, te devolvemos la diferencia completa, sin importar el plazo.</p>'''

for f,t,d,c in [('privacidad.html','Aviso de privacidad','Aviso de privacidad integral de Instituto Mara.',PRIV),('terminos.html','Términos y condiciones','Términos y condiciones de uso de Instituto Mara.',TERM),('reembolsos.html','Política de reembolsos','Política de reembolsos de Instituto Mara.',REEM)]:
    open(os.path.join(D,f),'w').write(BASE.format(titulo=t,desc=d,fecha=FECHA,cuerpo=c))
print('ok')
