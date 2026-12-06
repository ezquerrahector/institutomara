-- 6 dic 2026, Héctor: los prospectos ya NO regresan solos del call center por falta de gestión.
-- Se apaga la tarea programada (no se borra, por si algún día se quiere volver a encender).
-- En su lugar, el administrador tiene en Prospectos (empresas y alumnos) el filtro
-- «Sin contacto → Asignados, más de 30 días sin contacto» para decidir si los reasigna.
select cron.alter_job(
  (select jobid from cron.job where jobname = 'mara-callcenter-caducar'),
  active := false
);
-- Para volver a encenderla:
-- select cron.alter_job((select jobid from cron.job where jobname = 'mara-callcenter-caducar'), active := true);
