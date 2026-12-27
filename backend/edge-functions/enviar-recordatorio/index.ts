// Supabase Edge Function: enviar-recordatorio
// ----------------------------------------------------------------------------
// El administrador manda recordatorios de «continúa donde te quedaste» por
// correo, uno por alumno o a todos los pendientes. El aula arma la lista (nombre,
// curso, avance y siguiente lección) y esta función la envía con Brevo.
// Solo funciona si quien llama es administrador.
// Secretos (Supabase → Edge Functions → Secrets):
//   BREVO_API_KEY      → llave de API de Brevo (SMTP & API → API Keys)
//   CORREO_REMITENTE   → remitente verificado en Brevo (ej. hola@institutomara.com)
//   NOMBRE_REMITENTE   → (opcional) «Instituto Mara»
//   URL_AULA           → (opcional) dirección del aula

import { serve } from "https://deno.land/std@0.192.0/http/server.ts";

const URL_SB = Deno.env.get("SUPABASE_URL") || "";
const LLAVE = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY") || "";
const BREVO = Deno.env.get("BREVO_API_KEY") || "";
const REMITENTE = Deno.env.get("CORREO_REMITENTE") || "";
const NOMBRE = Deno.env.get("NOMBRE_REMITENTE") || "Instituto Mara";
const AULA = Deno.env.get("URL_AULA") || "https://institutomara.com/plataforma/";
const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
};
const json = (o: unknown, s = 200) =>
  new Response(JSON.stringify(o), { status: s, headers: { ...CORS, "Content-Type": "application/json" } });
const srv = { apikey: LLAVE, Authorization: `Bearer ${LLAVE}`, "Content-Type": "application/json" };
const e = (t: unknown) => String(t ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]!));

async function esAdmin(req: Request) {
  const token = (req.headers.get("Authorization") || "").replace(/^Bearer\s+/i, "");
  if (!token) return false;
  const r = await fetch(`${URL_SB}/auth/v1/user`, { headers: { apikey: LLAVE, Authorization: `Bearer ${token}` } });
  if (!r.ok) return false;
  const u = await r.json();
  const p = await fetch(`${URL_SB}/rest/v1/perfiles?id=eq.${u.id}&select=rol`, { headers: srv }).then((x) => x.json());
  return Array.isArray(p) && p[0] && p[0].rol === "admin";
}

function html(d: { nombre: string; curso: string; avance: number; siguiente?: string; cursoId: string }) {
  const url = `${AULA}?curso=${encodeURIComponent(d.cursoId)}`;
  const primer = String(d.nombre || "").split(" ")[0];
  return `<div style="font-family:Arial,Helvetica,sans-serif;max-width:560px;margin:auto;color:#0B1220">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-collapse:collapse"><tr><td bgcolor="#0B1220" style="background-color:#0B1220;background-image:linear-gradient(135deg,#0B1220,#1F3560);color:#ffffff;padding:26px;border-radius:16px 16px 0 0">
    <img src="https://institutomara.com/marca/logo-correo.png" alt="Instituto Mara" width="132" height="40" style="display:block;border:0;color:#F1ECE2;font-size:18px;font-weight:bold">
    <h1 style="margin:8px 0 0;font-size:24px;color:#ffffff">${e(primer)}, tu curso te está esperando</h1></td></tr></table>
  <div style="border:1px solid #E1E5EC;border-top:0;padding:24px;border-radius:0 0 16px 16px">
    <p style="font-size:16px;line-height:1.6">${d.avance > 0
      ? `Llevas <b>${d.avance}%</b> de <b>${e(d.curso)}</b>. ¡Vas muy bien! Con unos minutos hoy avanzas otra lección y te acercas a tu constancia.`
      : `Ya tienes tu lugar en <b>${e(d.curso)}</b> y tu primera lección te está esperando. Empieza hoy con solo 10 minutos.`}</p>
    <div style="background:#E9EDF4;border-radius:10px;height:12px;overflow:hidden;margin:14px 0">
      <div style="width:${Math.max(4, Math.min(100, d.avance))}%;background:#1F3560;height:12px"></div></div>
    ${d.siguiente ? `<p style="font-size:15px">Tu siguiente lección: <b>${e(d.siguiente)}</b></p>` : ""}
    <p style="text-align:center;margin:26px 0"><a href="${url}" style="background:#1F3560;color:#fff;text-decoration:none;padding:14px 26px;border-radius:999px;font-weight:bold;font-size:16px">Continuar donde me quedé</a></p>
    <p style="font-size:13px;color:#5B6472">Tu avance se guarda solo: entra desde el celular o la computadora.
    ¿Tienes dudas? Pregúntale al instructor desde la lección.</p></div></div>`;
}

function texto(d: { nombre: string; curso: string; avance: number; siguiente?: string; cursoId: string }) {
  const primer = String(d.nombre || "").split(" ")[0] || "Hola";
  return `${primer}, tu curso te está esperando.\n\n` +
    (d.avance > 0 ? `Llevas ${d.avance}% de ${d.curso}. ¡Vas muy bien!` : `Ya tienes tu lugar en ${d.curso} y tu primera lección te está esperando.`) +
    (d.siguiente ? `\nTu siguiente lección: ${d.siguiente}` : "") +
    `\n\nContinúa aquí: ${AULA}?curso=${encodeURIComponent(d.cursoId)}\n\nInstituto Mara`;
}

type Reactivacion = { usuarioId: string; nombre: string; correo: string; tipo: string; cursoId: null };
function textoReactivacion(d: Reactivacion) {
  return `Hola ${String(d.nombre || "").split(" ")[0]} 👋 Gracias por registrarte en Instituto Mara. Aún no has elegido tu primer curso.\n\nExplora nuestros cursos y rutas, estudia a tu ritmo y encuentra algo para tus objetivos: ${AULA}\n\n¿Necesitas ayuda para elegir? Responde este mensaje y con gusto te orientamos.`;
}
function htmlReactivacion(d: Reactivacion) {
  return `<div style="font-family:Arial,sans-serif;max-width:560px;margin:auto;color:#0B1220">
    <h1 style="background:#0B1220;color:#F1ECE2;padding:24px;font-size:24px">Elige tu primer curso en Instituto Mara</h1>
    <p style="white-space:pre-line;line-height:1.7">${e(textoReactivacion(d))}</p>
    <p style="margin:28px 0"><a href="${e(AULA)}" style="background:#1F3560;color:#fff;padding:14px 24px;border-radius:24px;text-decoration:none">Explorar cursos y rutas</a></p></div>`;
}
async function alumnoSinCursos(usuarioId: string): Promise<Reactivacion> {
  if(!/^[0-9a-f-]{36}$/i.test(usuarioId || "")) throw new Error("Alumno no válido.");
  const [perfil, inscripciones] = await Promise.all([
    fetch(`${URL_SB}/rest/v1/perfiles?id=eq.${encodeURIComponent(usuarioId)}&select=nombre,correo,rol`, {headers:srv}),
    fetch(`${URL_SB}/rest/v1/inscripciones?usuario_id=eq.${encodeURIComponent(usuarioId)}&select=id&limit=1`, {headers:srv}),
  ]);
  if(!perfil.ok || !inscripciones.ok) throw new Error("No se pudo comprobar el registro del alumno.");
  const usuarios = await perfil.json(), cursos = await inscripciones.json();
  if(!Array.isArray(usuarios) || !usuarios[0] || usuarios[0].rol !== "alumno") throw new Error("No se encontró el alumno.");
  if(!Array.isArray(cursos) || cursos.length) throw new Error("El alumno ya tiene una inscripción; no se envió la invitación.");
  return {usuarioId, nombre:usuarios[0].nombre, correo:usuarios[0].correo, tipo:"reactivacion", cursoId:null};
}

serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  if (req.method !== "POST") return json({error:"Método no permitido."}, 405);
  try {
    if (!(await esAdmin(req))) return json({ error: "Solo el administrador puede enviar recordatorios." }, 403);
    const solicitud = await req.json();
    if(solicitud.accion === "capacidades") return json({reactivacion:true, correoConfigurado:!!BREVO && !!REMITENTE});
    if (!BREVO || !REMITENTE) {
      return json({ error: "Falta configurar el envío de correos: agrega los secretos BREVO_API_KEY y CORREO_REMITENTE en Supabase." }, 500);
    }
    const { lista } = solicitud;
    if (!Array.isArray(lista) || !lista.length) return json({ error: "No hay alumnos para recordar." }, 400);
    if (lista.length > 200) return json({ error: "Máximo 200 recordatorios por envío." }, 400);

    const fallas: string[] = [], advertencias: string[] = [];
    const confirmados: {usuarioId:string; cursoId:string|null}[] = [];
    const procesados = new Set<string>();
    for (const entrada of lista) {
      let d = entrada;
      try {
        if(!d || !d.usuarioId) throw new Error("Falta el alumno.");
        const clave = `${d.usuarioId}:${d.tipo === "reactivacion" ? "reactivacion" : d.cursoId}`;
        if(procesados.has(clave)) continue;
        procesados.add(clave);
        if(d.tipo === "reactivacion") d = await alumnoSinCursos(d.usuarioId);
        else if(!d.cursoId || !d.curso) throw new Error("Falta el curso del recordatorio.");
        if(!d.correo) throw new Error("El alumno no tiene correo.");
        const reactivar = d.tipo === "reactivacion";
        const r = await fetch("https://api.brevo.com/v3/smtp/email", {
          method: "POST",
          headers: { "api-key": BREVO, "Content-Type": "application/json", accept: "application/json" },
          body: JSON.stringify({
            sender: { email: REMITENTE, name: NOMBRE },
            to: [{ email: d.correo, name: d.nombre || "" }],
            subject: reactivar ? "Elige tu primer curso en Instituto Mara" : `${String(d.nombre || "").split(" ")[0] || "Hola"}, continúa ${d.curso} donde te quedaste`,
            htmlContent: reactivar ? htmlReactivacion(d) : html(d),
            textContent: reactivar ? textoReactivacion(d) : texto(d),
          }),
        });
        if(!r.ok) throw new Error(`El servicio de correo respondió ${r.status}.`);
        confirmados.push({usuarioId:d.usuarioId, cursoId:d.cursoId || null});
        // Un fallo del historial no convierte en fallido un correo ya enviado.
        try {
          const registro = await fetch(`${URL_SB}/rest/v1/recordatorios`, {
            method: "POST", headers: { ...srv, Prefer: "return=minimal" },
            body: JSON.stringify({ usuario_id: d.usuarioId, curso_id: d.cursoId || null, canal: "correo" }),
          });
          if(!registro.ok) throw new Error("registro");
        } catch { advertencias.push("Se envió un correo, pero no se pudo guardar su historial. No lo reenvíes por este motivo."); }
      } catch(err) { fallas.push(`${d?.correo || d?.usuarioId || "Alumno"}: ${err instanceof Error ? err.message : String(err)}`); }
    }
    return json({ ok: true, enviados:confirmados.length, confirmados, fallas, advertencias });
  } catch (err) {
    return json({ error: String(err) }, 500);
  }
});
