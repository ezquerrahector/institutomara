/* Instituto Mara — Comisión única de 35 % (6 dic 2026).
   Héctor: el callcenter (y los operadores internos) ganan 35 % de todo lo que se genere:
   primer pago, cada mensualidad mientras la empresa pague, pago anual y ventas a alumnos.
   La base es lo cobrado menos IVA (ya no se descuenta la comisión de Mercado Pago). */

-- 1. Planes: 35 % también en cada mensualidad (rangos y planes ya creados que no se cancelaron).
update planes_rangos set comision_inicial_pct = 35, comision_recurrente_pct = 35;
update empresas_planes set comision_recurrente_pct = 35, comision_inicial_pct = 35 where estado <> 'cancelado';

-- 2. Ventas a alumnos: 35 % (antes 20 %).
update ajustes set alumno_comision_pct = 35;

-- 3. Base de la comisión de empresas: lo cobrado menos IVA.
do $$
declare f record; def text;
begin
  for f in select p.oid from pg_proc p where p.pronamespace = 'public'::regnamespace and p.proname in ('plan_registrar_pago', 'plan_cambio_pagado') loop
    def := pg_get_functiondef(f.oid);
    if position('base := greatest(0, round(coalesce(p_neto, p_monto) - iva, 2));' in def) = 0 then
      raise exception 'No encontré la línea de la base en %', f.oid::regprocedure;
    end if;
    def := replace(def, 'base := greatest(0, round(coalesce(p_neto, p_monto) - iva, 2));', 'base := greatest(0, round(p_monto - iva, 2));   -- 35 % sobre lo cobrado sin IVA (6 dic 2026)');
    execute def;
  end loop;
end $$;

-- 4. «Mis comisiones» del agente: el concepto de los planes lleva el nombre de la empresa.
do $$
declare def text;
begin
  def := pg_get_functiondef('agente_mis_comisiones()'::regprocedure);
  def := replace(def, '''concepto'', c.nota,',
    '''concepto'', coalesce(c.nota, (select ''Plan · '' || e.nombre from empresas_planes p join empresas e on e.id = p.empresa_id where p.id = c.plan_id)),');
  execute def;
end $$;
