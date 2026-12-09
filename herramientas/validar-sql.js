#!/usr/bin/env node
/* Comprueba los retos de SQL de un diplomado antes de generarlo.
   Uso: node herramientas/validar-sql.js herramientas/diplomados-nuevos/<id>
   Para cada reto: la solución corre sin error en la base de práctica (meta.base), devuelve filas
   (o cambia la base si tiene «verificar») y una consulta trivial (SELECT * de la primera tabla) no la aprueba. */
const fs = require('fs'), path = require('path');
const RAIZ = path.join(__dirname, '..'), dir = process.argv[2];
const meta = JSON.parse(fs.readFileSync(path.join(dir, 'meta.json'), 'utf8'));
const base = fs.readFileSync(path.join(RAIZ, 'plataforma', meta.base), 'utf8');
const init = require(path.join(RAIZ, 'plataforma/vendor/sqljs/sql-wasm.js'));
const norm = v => v === null ? '∅' : typeof v === 'number' ? String(Math.round(v * 100) / 100) : String(v).trim();
const firma = (r, orden) => { if (!r) return 'vacío'; const f = r.values.map(x => x.map(norm).join('|')); if (!orden) f.sort(); return r.columns.length + ':' + f.join('\n'); };
init().then(SQL => {
  const nueva = () => { const db = new SQL.Database(); db.exec(base); return db; };
  const medir = (db, v) => { try { return db.exec(v)[0]; } catch (e) { return null; } };
  const correr = (db, t) => { const r = db.exec(t); return r.length ? r[r.length - 1] : null; };
  const errores = []; let n = 0;
  const revisar = (donde, X) => (X.retos || []).forEach((r, k) => { n++; const d = donde + ' reto ' + (k + 1);
    try { const db = nueva(); const x = correr(db, r.solucion); const res = r.verificar ? db.exec(r.verificar)[0] : x;
      if (!res || !res.values.length) errores.push(d + ': la solución no devuelve filas');
      if (r.verificar) { const db0 = nueva(); if (firma(medir(db0, r.verificar)) === firma(res)) errores.push(d + ': la solución no cambia lo que mide «verificar»'); }
      const db2 = nueva(); const triv = r.verificar ? medir(db2, r.verificar) : correr(db2, 'SELECT * FROM clientes');
      if (!/^SELECT \* FROM clientes;?$/i.test(r.solucion.trim()) && firma(triv, r.orden) === firma(res, r.orden)) errores.push(d + ': una consulta trivial ya lo aprueba');
      if (/"/.test(r.solucion)) errores.push(d + ': comillas dobles en la solución');
      if (r.requiere && r.solucion.toUpperCase().replace(/\s+/g, ' ').indexOf(r.requiere.toUpperCase()) < 0) errores.push(d + ': la solución no usa «' + r.requiere + '»');
    } catch (e) { errores.push(d + ': ' + e.message + ' · ' + r.solucion); } });
  for (const f of fs.readdirSync(dir).filter(f => /^m[0-9].*\.json$/.test(f)).sort()) {
    JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8')).modulos.forEach((m, i) => {
      m.lecciones.forEach((l, j) => { if (l.sql) revisar(f + ' ' + m.t.slice(0, 25) + ' L' + (j + 1), Array.isArray(l.sql) ? { retos: l.sql } : l.sql); });
      if (m.lab && m.lab.sql) revisar(f + ' ' + m.t.slice(0, 25) + ' lab', m.lab.sql);
    }); }
  console.log(n + ' retos revisados' + (errores.length ? '\n' + errores.join('\n') : ' · sin errores'));
  process.exit(errores.length ? 1 : 0);
});
