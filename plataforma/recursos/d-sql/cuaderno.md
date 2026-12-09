# Cuaderno de trabajo — SQL desde Cero: Consulta y Analiza Bases de Datos

Instituto Mara · 30 horas de trabajo activo. Úsalo junto con la plataforma: aquí están los retos, las prácticas aplicadas y los laboratorios para trabajarlos en papel.

## Cómo trabajar

Por lección: lectura (10 min), caso y comprobación (10 min), práctica aplicada (20 min), contraste con el modelo y revisión (5 min).


## 1. Qué es una base de datos y tu primera consulta

### Reto · 90 minutos

Imagina que entras como auxiliar de datos a Papelería Colibrí. En los primeros 20 minutos explora las cinco tablas con SELECT * y anota, para cada una, de qué trata, cuántas filas tiene y qué columna identifica cada fila. En los siguientes 40 minutos escribe cinco consultas limpias (con comentario, mayúsculas y alias) que la dueña podría pedirte: lista de precios, directorio de clientes, lista de pedidos con fecha y estatus, plantilla de empleados y existencias. En 20 minutos ejecútalas en los ejercicios y corrige errores. En los últimos 10 minutos escribe una nota de media página para la dueña explicando qué contiene su base de datos.

**Entregable:** Una ficha con la descripción de las cinco tablas, cinco consultas limpias y comentadas que funcionan, y una nota de media página en lenguaje sencillo para la dueña.

**Autoevaluación:** Revisa: cada tabla está descrita en una frase con su número de filas y su identificador; las cinco consultas se ejecutan sin error; cada consulta tiene comentario, palabras clave en mayúsculas y alias donde ayudan; y la nota se entiende sin saber SQL.

### 1.1 De la libreta a la tabla: qué es una base de datos

Diseña en papel tu primera base de datos. 1) Elige un negocio o área que conozcas (tu trabajo, una tienda, un consultorio). 2) Escribe de dos a cuatro tablas que necesitaría, cada una sobre una sola cosa. 3) Para una de ellas, anota cinco columnas con su tipo de dato (texto, número o fecha). 4) Escribe tres filas de ejemplo inventadas. 5) Explica en dos líneas qué problema de hoy se resolvería si esos datos estuvieran en una base de datos.

**Contraste:** Modelo: «Negocio: taller mecánico de mi tío. Tablas: clientes, vehículos, servicios. Tabla vehículos: placas (texto), marca (texto), año (número), kilometraje (número), id del cliente (número). Filas: ABC-123-D, sedán, 2018, 85 000, cliente 4; XYZ-987-A, camioneta, 2021, 40 000, cliente 7; JKL-456-B, compacto, 2015, 132 000, cliente 4. Problema que resuelve: hoy los servicios se anotan en una libreta y no se sabe cuándo le toca afinación a cada auto; con la base se podría consultar en segundos.» Es bueno porque cada tabla trata de una sola cosa y los vehículos apuntan a su cliente.

**Mi revisión:** ______________________________________________

### 1.2 Qué es SQL y por qué lo piden tantos empleos

Haz tu mapa de uso de SQL. 1) Escribe tres preguntas que en tu trabajo (o en uno que quieras tener) hoy contestas a mano, pides a alguien más o no puedes contestar. 2) Para cada una, anota de qué tablas saldría la respuesta. 3) Busca dos vacantes que pidan SQL en el área que te interesa y copia qué tareas mencionan. 4) Cierra con una frase: qué cambiaría en tu semana si pudieras consultar los datos tú mismo.

**Contraste:** Modelo: «Preguntas: 1) ¿Qué productos se agotaron este mes? Sale de productos y movimientos de inventario. 2) ¿Qué clientes no han comprado en 90 días? Sale de clientes y pedidos. 3) ¿Qué vendedor tuvo más devoluciones? Sale de ventas y devoluciones. Vacantes: analista de inventarios (reportes semanales de existencias, conciliar con el sistema) y auxiliar de compras (consultar el historial de proveedores). Lo que cambiaría: dejaría de esperar dos días el reporte del lunes y podría responder al gerente en la misma junta.» Es bueno porque conecta cada pregunta con tablas concretas.

**Mi revisión:** ______________________________________________

### 1.3 Tu primera consulta: SELECT y FROM

Escribe tus primeras consultas para tu propio caso. 1) Retoma la tabla que diseñaste en la lección 1 (o inventa una). 2) Escribe la consulta que muestre todas sus columnas. 3) Escribe otra que muestre solo dos o tres columnas que le servirían a tu jefe o cliente. 4) Explica qué columna nunca incluirías en un reporte para otras áreas y por qué. 5) Escribe a mano el resultado que esperarías con tus filas de ejemplo.

**Contraste:** Modelo: «Tabla: vehiculos. Consulta 1: SELECT * FROM vehiculos; Consulta 2: SELECT placas, marca, kilometraje FROM vehiculos; para que el mecánico sepa qué servicio toca. No incluiría el id del cliente ni su celular en una lista que se pega en el taller, porque son datos personales que no hacen falta para trabajar. Resultado esperado: tres filas con placas, marca y kilometraje.» Es bueno porque distingue explorar de reportar y cuida los datos personales.

**Mi revisión:** ______________________________________________

### 1.4 Escribe SQL claro: alias, comentarios y reglas básicas

Reescribe una consulta desordenada. 1) Toma esta consulta: select nombre,ciudad,correo,celular from clientes. 2) Reescríbela con palabras clave en mayúsculas, una parte por renglón y alias claros para un reporte de cobranza. 3) Agrega un comentario inicial que diga qué pregunta responde y para quién es. 4) Anota qué columna quitarías si el reporte fuera para una persona externa a la empresa. 5) Escribe una regla personal de estilo que vas a seguir desde hoy.

**Contraste:** Modelo: «-- Contactos de clientes para cobranza (pedido de Lucía, administración)
SELECT nombre AS cliente,
       ciudad,
       correo AS email,
       celular AS whatsapp
FROM clientes;
Si fuera para alguien externo quitaría el celular y el correo, porque son datos personales y no hacen falta para su trabajo. Mi regla: toda consulta que guardo empieza con un comentario de para qué y para quién.» Es bueno porque se lee de un vistazo y cuida datos personales.

**Mi revisión:** ______________________________________________

### Laboratorio — Primer día en Papelería Colibrí

Leticia, de 52 años, es dueña de Papelería Colibrí, con tienda física, venta en línea y pedidos por WhatsApp. Acaba de contratarte porque nadie en el equipo sabe sacar información del sistema y cada pregunta se resuelve contando a mano. Hoy te hace cuatro peticiones.

**1.** Escena 1: Leticia te dice: «Quiero saber qué tengo en el sistema, pero no me hables en términos técnicos».

Consigna: explícale en cinco líneas, sin tecnicismos, qué es una tabla, una fila y una columna usando ejemplos de su propia papelería.

**2.** Escena 2: Te pide la lista de precios para imprimirla y pegarla en el mostrador. En la tabla de productos también están el costo y las existencias.

Consigna: escribe la consulta que usarías, con comentario y alias, y explica por qué no incluyes el costo.

**3.** Escena 3: Un vendedor te pregunta si al ejecutar SELECT * FROM clientes «se pueden borrar los clientes».

Consigna: respóndele en tres líneas qué hace SELECT y qué no hace, y qué cuidado sí debe tener con la información que ve.

**4.** Escena 4: Leticia quiere que el próximo auxiliar entienda tu trabajo si tú no estás.

Consigna: escribe una guía breve con tus tres reglas de estilo para escribir consultas y un ejemplo de consulta comentada.


## 2. Filtrar datos con WHERE

### Reto · 90 minutos

Papelería Colibrí prepara su temporada de regreso a clases y te pide cinco listas. En 15 minutos escribe en papel cada petición como condición: productos de las categorías Cuadernos, Escritura y Mochilas con menos de 30 piezas; productos agotados; pedidos pendientes de cualquier canal; clientes sin correo o sin celular; y pedidos de febrero a abril que no fueron cancelados. En 45 minutos escribe y prueba cada consulta en el ejercicio libre del laboratorio, revisando tres filas de cada resultado. En 20 minutos anota en cada una qué borde o qué NULL podría engañarte. En 10 minutos escribe un mensaje breve para la dueña con lo que encontraste.

**Entregable:** Cinco consultas con WHERE que funcionan, cada una con su comentario, una nota de riesgos (bordes y NULL) y un mensaje de cinco renglones para la dueña con los hallazgos.

**Autoevaluación:** Revisa: cada consulta responde exactamente su petición; los filtros que mezclan AND y OR llevan paréntesis; las fechas están en formato AAAA-MM-DD y los textos entre comillas simples; los datos faltantes se buscan con IS NULL; y el mensaje dice qué hacer, no solo qué hay.

### 2.1 WHERE: quedarte solo con las filas que te sirven

Traduce peticiones a filtros. 1) Escribe cuatro peticiones reales o inventadas de tu trabajo que contengan un número (por ejemplo, «facturas de más de 5 000»). 2) Para cada una, escribe la condición WHERE. 3) Marca en cuáles el borde es ambiguo («más de», «hasta», «menos de») y escribe la pregunta que harías para aclararlo. 4) Elige una y describe cómo comprobarías que el resultado tiene sentido.

**Contraste:** Modelo: «1) Clientes con saldo de más de 5 000: WHERE saldo > 5000. 2) Pedidos de hasta 3 piezas: WHERE cantidad  0. Ambiguo: en la 1 preguntaría si un saldo de exactamente 5 000 entra. Comprobación: ordenaría el resultado y revisaría que el saldo más bajo sea mayor a 5 000 y que no falte un cliente que sé que debe mucho.» Es bueno porque anticipa el borde y verifica.

**Mi revisión:** ______________________________________________

### 2.2 Textos y fechas: comillas, formatos y búsquedas con LIKE

Diseña búsquedas de texto. 1) Escribe tres búsquedas que harías en una tabla de tu trabajo con nombres o descripciones (por ejemplo, todos los productos de una marca, los correos de un dominio, los folios que empiezan con una serie). 2) Escribe la condición con LIKE para cada una y explica dónde pusiste el % y por qué. 3) Escribe un filtro de fechas para «el mes pasado» con dos fechas en formato AAAA-MM-DD. 4) Anota un riesgo de cada búsqueda: qué podría colarse o quedarse fuera.

**Contraste:** Modelo: «1) Folios de la serie A: WHERE folio LIKE 'A-%' (empieza con A-). 2) Clientes de un dominio: WHERE correo LIKE '%@constructora.mx' (termina). 3) Productos con la palabra tornillo: WHERE descripcion LIKE '%tornillo%' (en cualquier parte). Fechas del mes pasado: WHERE fecha >= '2026-11-01' AND fecha  'cancelada'. Entra: paciente de Irapuato con cita el 10 de febrero, asistida. No entra: paciente de Celaya con cita el 5 de abril, porque está fuera del rango.» Es bueno porque cada condición es visible y se prueba con ejemplos.

**Mi revisión:** ______________________________________________

### 2.4 Los datos que faltan: NULL, IS NULL e IS NOT NULL

Haz un diagnóstico de datos faltantes. 1) Elige una tabla de tu trabajo o la de clientes de Papelería Colibrí. 2) Enumera las columnas donde un dato faltante causaría un problema y describe ese problema (no se puede cobrar, no se puede contactar, etc.). 3) Escribe la consulta con IS NULL que encontraría cada caso. 4) Propón una regla de captura para que no vuelva a pasar. 5) Escribe qué harías con los registros que ya tienen datos faltantes.

**Contraste:** Modelo: «Tabla: proveedores. Columnas críticas: RFC (sin él no se puede facturar), correo (no llegan órdenes de compra), cuenta bancaria (no se puede pagar). Consultas: WHERE rfc IS NULL; WHERE correo IS NULL; WHERE cuenta_clabe IS NULL. Regla: el sistema no deja guardar un proveedor sin RFC ni correo. Con los existentes: lista semanal para que compras los complete, empezando por los proveedores con pagos próximos.» Es bueno porque conecta cada NULL con su consecuencia y propone prevenir.

**Mi revisión:** ______________________________________________

### Laboratorio — La temporada de regreso a clases

Leticia quiere que Papelería Colibrí llegue preparada al regreso a clases. Te pide revisar qué productos hay que resurtir, qué pedidos siguen abiertos y a qué clientes se les puede avisar de las promociones.

**1.** Escena 1: Leticia te dice: «Quiero saber qué cuadernos, plumas y mochilas se están acabando».

Consigna: escribe la condición WHERE que usarías, explica qué número tomaste como «se están acabando» y la pregunta que le harías a Leticia para confirmarlo.

**2.** Escena 2: Al revisar los pedidos, ves que hay pendientes de los tres canales y uno tiene más de una semana.

Consigna: escribe la consulta para listar los pendientes del más antiguo al más reciente (puedes intuir cómo ordenar; lo verás a fondo en el módulo 3) y redacta un mensaje para el equipo de entregas.

**3.** Escena 3: Leticia quiere mandar promociones por correo a sus clientes de Querétaro y Puebla, pero sospecha que no todos tienen correo.

Consigna: escribe dos consultas: la de quienes sí pueden recibir el correo y la de quienes no tienen correo, y propone qué hacer con los segundos.

**4.** Escena 4: Un vendedor escribe WHERE ciudad = 'Puebla' OR ciudad = 'Querétaro' AND correo IS NOT NULL y obtiene un cliente sin correo en la lista.

Consigna: explícale en cuatro líneas qué pasó y escribe la versión corregida de dos maneras: con paréntesis y con IN.


## 3. Ordenar, limitar y transformar resultados

### Reto · 90 minutos

Leticia quiere una lista de precios inteligente para su equipo de ventas. En 15 minutos define qué columnas tendrá: producto, categoría, precio, ganancia por pieza, margen en porcentaje, rango de precio (Económico, Medio o Premium) y si está agotado. En 45 minutos escribe y prueba la consulta en el laboratorio, con alias claros, ROUND donde haga falta y ordenada por categoría y por margen descendente. En 20 minutos escribe una segunda versión con solo los 5 productos de mayor margen que tengan existencias. En 10 minutos redacta tres recomendaciones para Leticia basadas en lo que ves.

**Entregable:** Dos consultas que funcionan (lista completa y top 5 de margen con existencias) y una nota con tres recomendaciones de venta basadas en los resultados.

**Autoevaluación:** Revisa: todos los cálculos tienen alias con unidad; el margen usa decimales y está redondeado; el CASE tiene ELSE y END y sus rangos no se enciman; el top 5 usa ORDER BY antes de LIMIT y excluye los agotados; y cada recomendación se apoya en un dato concreto del resultado.

### 3.1 ORDER BY: poner los resultados en el orden que necesitas

Define el orden de tus reportes. 1) Elige tres reportes o listas que usas o recibes (por ejemplo, pendientes, ventas, inventario). 2) Para cada uno, escribe quién lo lee y qué quiere ver primero. 3) Escribe su ORDER BY con una o dos columnas y la dirección de cada una. 4) Explica qué decide la segunda columna en caso de empate. 5) Anota un caso donde un orden equivocado llevaría a una mala decisión.

**Contraste:** Modelo: «1) Pendientes de soporte, para el supervisor: ORDER BY prioridad DESC, fecha_alta ASC (lo urgente y más viejo primero). 2) Ventas del mes, para la dirección: ORDER BY total DESC (los mejores vendedores arriba). 3) Inventario, para compras: ORDER BY existencias ASC (lo que se agota arriba). Empate en 1: entre dos tickets urgentes atiendo primero el más antiguo. Mal orden: si el inventario saliera de mayor a menor, compras vería primero lo que sobra y podría no resurtir lo agotado.» Es bueno porque el orden sale de lo que necesita quien lee.

**Mi revisión:** ______________________________________________

### 3.2 Los primeros resultados y sin repetidos: LIMIT y DISTINCT

Arma tus propios «top». 1) Escribe tres preguntas de tu trabajo que empiecen con «los N más…» o «los N menos…». 2) Para cada una, escribe el ORDER BY y el LIMIT. 3) Escribe una pregunta del tipo «¿qué valores distintos hay?» y su consulta con DISTINCT. 4) Explica qué harías si dos registros empatan justo en el lugar del corte (por ejemplo, el quinto y el sexto tienen el mismo valor).

**Contraste:** Modelo: «1) Los 5 clientes con más compras: ORDER BY total_compras DESC LIMIT 5. 2) Los 3 productos con menos existencias: ORDER BY existencias ASC LIMIT 3. 3) Los 10 tickets más antiguos sin resolver: WHERE estatus = 'abierto' ORDER BY fecha ASC LIMIT 10. Distintos: SELECT DISTINCT proveedor FROM compras; para saber con cuántos proveedores trabajamos. Empate: agregaría una segunda columna al ORDER BY, como el nombre, para que el corte sea siempre el mismo, y avisaría en el reporte que hay un empate en el quinto lugar.» Es bueno porque piensa en los empates.

**Mi revisión:** ______________________________________________

### 3.3 Calcular dentro de la consulta: operaciones, ROUND y alias

Diseña los cálculos de tu reporte. 1) Elige una tabla con números de tu trabajo (ventas, inventario, nómina, cotizaciones). 2) Escribe tres columnas calculadas útiles, cada una con su fórmula, su alias y su unidad. 3) Señala en cuál podría aparecer el problema de la división entre enteros y cómo lo evitas. 4) Elige el cálculo con el que ordenarías el reporte y explica por qué ese y no otro.

**Contraste:** Modelo: «Tabla: cotizaciones. 1) subtotal = cantidad * precio_unitario AS subtotal (pesos). 2) iva = ROUND(cantidad * precio_unitario * 0.16, 2) AS iva (pesos). 3) descuento_pct = ROUND(descuento * 100.0 / (cantidad * precio_unitario), 1) AS descuento_pct (porcentaje). Riesgo de enteros: en el 3, por eso uso 100.0. Ordenaría por descuento_pct DESC, porque el gerente quiere revisar primero las cotizaciones con descuentos más altos antes de aprobarlas.» Es bueno porque cada cálculo tiene unidad y propósito.

**Mi revisión:** ______________________________________________

### 3.4 Funciones de texto y fecha, y CASE para clasificar

Convierte un reporte técnico en uno legible. 1) Elige una tabla con códigos, fechas o números que confunden a quien no es del área. 2) Escribe una columna con CASE que traduzca un código a palabras. 3) Escribe otra con CASE que agrupe un número en rangos con nombre. 4) Escribe una columna con una función de texto o fecha que facilite leer o filtrar. 5) Muestra cómo se vería una fila antes y después.

**Contraste:** Modelo: «Tabla: tickets de soporte. 1) CASE WHEN prioridad = 1 THEN 'Urgente' WHEN prioridad = 2 THEN 'Normal' ELSE 'Baja' END AS prioridad_txt. 2) CASE WHEN horas_abierto Leticia nota que sus vendedores ofrecen siempre los productos más caros, aunque no siempre son los que más le dejan. Te pide una lista que muestre cuánto gana el negocio con cada producto y cuáles conviene empujar.

**1.** Escena 1: Leticia mira la lista ordenada por ganancia en pesos y dice: «Ya ves, hay que vender puras mochilas».

Consigna: explícale en cinco líneas la diferencia entre ganancia en pesos y margen en porcentaje, con un ejemplo de su propia tabla, y qué pregunta falta para decidir (rotación, existencias).

**2.** Escena 2: Un vendedor pide «los productos que más dejan» para recomendarlos, pero dos de ellos están agotados.

Consigna: escribe la consulta que le darías, explicando por qué filtras existencias y cómo eliges entre ganancia en pesos y margen.

**3.** Escena 3: El encargado de compras quiere un semáforo de inventario, pero no se pone de acuerdo con Leticia sobre cuántas piezas son «por agotarse».

Consigna: redacta la pregunta que les harías para fijar los límites y escribe el CASE con los límites que propongas y su justificación.

**4.** Escena 4: Leticia quiere imprimir la lista para el mostrador con etiquetas legibles y sin datos internos.

Consigna: escribe la consulta final con alias claros, rangos de precio con CASE y sin costo ni margen, y explica qué columnas quitaste y por qué.


## 4. Resumir datos: contar, sumar y agrupar

### Reto · 90 minutos

Leticia quiere su primer reporte de cierre del semestre. En 15 minutos define cinco preguntas: pedidos por estatus; pedidos por canal sin contar cancelados; pedidos por mes; clientes con dos o más pedidos; y existencias por categoría. En 45 minutos escribe cada consulta construyéndola paso a paso en el laboratorio. En 20 minutos cuadra al menos dos de ellas contra un total general y anota si cuadran. En 10 minutos redacta un resumen de seis renglones con lo más importante para Leticia.

**Entregable:** Cinco consultas agrupadas que funcionan, dos cuadres documentados y un resumen ejecutivo de seis renglones.

**Autoevaluación:** Revisa: cada consulta agrupa por la columna correcta y solo muestra columnas agrupadas o resumidas; las condiciones de fila están en WHERE y las de grupo en HAVING; los cuadres comparan contra un total general y explican cualquier diferencia; y el resumen dice qué hacer con los hallazgos.

### 4.1 Funciones de resumen: COUNT, SUM, AVG, MIN y MAX

Diseña tu tablero de cinco números. 1) Elige un área (ventas, inventario, cobranza, personal) y escribe cinco preguntas que se contestan con un solo número. 2) Para cada una, escribe la función de agregación, la columna y el WHERE si hace falta. 3) Señala en cuáles importa la diferencia entre COUNT(*), COUNT(columna) y COUNT(DISTINCT). 4) Escribe junto a cada número cómo explicarías en una frase qué se contó.

**Contraste:** Modelo: «Área: cobranza. 1) Facturas vencidas: COUNT(*) WHERE vencimiento  'cancelado' GROUP BY vendedor ORDER BY vendido DESC; Resultado: Karla 48 300; Óscar 41 900; Diego 39 700.» Es bueno porque separa grupo, medida y filtro.

**Mi revisión:** ______________________________________________

### 4.3 HAVING: filtrar grupos, no filas

Separa condiciones de fila y de grupo. 1) Escribe dos preguntas de tu trabajo que tengan una condición sobre cada registro y otra sobre un total (por ejemplo, «vendedores que este mes vendieron más de 50 000 en productos de temporada»). 2) Para cada una, separa qué va en WHERE y qué va en HAVING. 3) Escribe la consulta completa de una de ellas. 4) Explica con tus palabras a un compañero por qué la condición del total no puede ir en WHERE.

**Contraste:** Modelo: «Pregunta: sucursales que en noviembre tuvieron más de 30 devoluciones de productos electrónicos. WHERE: fecha de noviembre y categoría electrónica (se ven en cada devolución). HAVING: COUNT(*) > 30 (se ve en el grupo). SELECT sucursal, COUNT(*) AS devoluciones FROM devoluciones WHERE fecha BETWEEN '2026-11-01' AND '2026-11-30' AND categoria = 'Electrónica' GROUP BY sucursal HAVING COUNT(*) > 30; Explicación: el número de devoluciones de una sucursal no existe en ninguna fila; aparece hasta que juntamos las filas de esa sucursal.» Es bueno porque la explicación es clara.

**Mi revisión:** ______________________________________________

### 4.4 Cómo «piensa» una consulta: el orden en que se ejecuta

Depura una consulta por pasos. 1) Elige una consulta agrupada que hayas escrito en este módulo o una de tu trabajo. 2) Reescríbela en cuatro versiones: solo FROM y WHERE; con GROUP BY; con HAVING; completa con ORDER BY y LIMIT. 3) Anota qué revisarías en el resultado de cada versión. 4) Escribe una consulta de cuadre contra un total conocido y explica qué significaría que no cuadre.

**Contraste:** Modelo: «Consulta: ventas por vendedor del trimestre, solo quienes pasan de 100 000. V1: SELECT * FROM ventas WHERE fecha BETWEEN … — reviso que no haya canceladas y que las fechas sean del trimestre. V2: … GROUP BY vendedor con SUM(total) — reviso que estén todos los vendedores. V3: … HAVING SUM(total) > 100000 — reviso que nadie con 99 000 aparezca. V4: ORDER BY vendido DESC LIMIT 10. Cuadre: SELECT SUM(total) del mismo WHERE debe ser igual a la suma de V2. Si no cuadra, hay ventas sin vendedor (NULL) o un filtro de más.» Es bueno porque cada paso tiene su revisión.

**Mi revisión:** ______________________________________________

### Laboratorio — El cierre del semestre

Es 30 de junio y Leticia tiene junta con su contadora, Marisol, para revisar el semestre de Papelería Colibrí. Nunca había tenido números por canal ni por mes; hasta hoy los calculaba con los tickets de la caja.

**1.** Escena 1: Marisol pregunta: «¿Cuántas ventas tuvimos?». Leticia responde que 30, pero Marisol quiere saber si eso incluye cancelados y pendientes.

Consigna: escribe las consultas que separan los pedidos por estatus y redacta la respuesta precisa a la pregunta de Marisol.

**2.** Escena 2: Leticia quiere saber si vender por WhatsApp vale la pena, porque le quita mucho tiempo.

Consigna: escribe una consulta que compare canales y explica qué otra información pedirías para decidir (tiempo invertido, importe por pedido).

**3.** Escena 3: Marisol nota que la suma de pedidos por mes no coincide con el total que le diste.

Consigna: describe paso a paso cómo revisarías la diferencia y escribe la consulta de cuadre.

**4.** Escena 4: Leticia pregunta qué productos se venden más para comprar más en el siguiente semestre.

Consigna: escribe la consulta de piezas por producto con HAVING y explica por qué conviene ver piezas y también importe antes de decidir la compra.


## 5. Relacionar tablas con JOIN

### Reto · 90 minutos

Leticia quiere conocer a sus clientes. En 15 minutos dibuja el camino de llaves entre clientes, pedidos, detalle_pedido y productos. En 45 minutos escribe cuatro consultas: gasto total por cliente; clientes que nunca han comprado; productos nunca vendidos; e importe por categoría y canal. En 20 minutos cuadra el importe total de la tercera y cuarta contra la suma de toda la tabla de detalle. En 10 minutos escribe tres acciones concretas para Leticia a partir de lo que encontraste.

**Entregable:** Un diagrama de llaves, cuatro consultas con JOIN o LEFT JOIN que funcionan, un cuadre documentado y tres acciones comerciales concretas.

**Autoevaluación:** Revisa: cada ON une una llave foránea con su llave primaria; las preguntas sobre lo que no ocurrió usan LEFT JOIN con IS NULL; los conteos de pedidos usan DISTINCT cuando hay detalle; el cuadre coincide o explica la diferencia; y cada acción se apoya en un resultado.

### 5.1 Por qué los datos viven en varias tablas: llaves primarias y foráneas

Normaliza una hoja que conozcas. 1) Toma una hoja de cálculo de tu trabajo (o la de Gilberto) donde se repitan datos. 2) Señala qué datos se repiten y qué problema causan. 3) Propón las tablas en que la separarías, cada una sobre una sola cosa. 4) Escribe la llave primaria de cada tabla y las llaves foráneas que las conectan. 5) Dibuja con flechas cómo se relacionan.

**Contraste:** Modelo: «Hoja: control de servicios del taller (fecha, cliente, celular, placas, modelo, servicio, costo). Se repiten: cliente y celular en cada servicio, modelo en cada visita del mismo auto. Tablas: clientes (id, nombre, celular); vehiculos (id, placas, modelo, cliente_id); servicios (id, fecha, vehiculo_id, tipo, costo). Llaves foráneas: vehiculos.cliente_id → clientes.id; servicios.vehiculo_id → vehiculos.id. Flechas: servicios → vehiculos → clientes.» Es bueno porque cada dato vive en un solo lugar y las flechas muestran cómo reconstruir la hoja original.

**Mi revisión:** ______________________________________________

### 5.2 INNER JOIN: unir dos tablas por su llave

Escribe tus primeros JOIN con tu propio diseño. 1) Retoma las tablas que diseñaste en la lección anterior. 2) Escribe una pregunta que necesite datos de dos tablas. 3) Escribe el JOIN con alias de tabla y el ON correcto. 4) Escribe otra pregunta que agregue un WHERE. 5) Explica qué filas no aparecerían por ser INNER JOIN y si eso es un problema para la pregunta.

**Contraste:** Modelo: «Pregunta 1: placas y nombre del dueño de cada vehículo. SELECT v.placas, c.nombre FROM vehiculos v JOIN clientes c ON v.cliente_id = c.id; Pregunta 2: servicios de noviembre con placas. SELECT s.fecha, s.tipo, v.placas FROM servicios s JOIN vehiculos v ON s.vehiculo_id = v.id WHERE s.fecha BETWEEN '2026-11-01' AND '2026-11-30'; No aparecen: clientes sin vehículo registrado y vehículos sin servicios. Para estas preguntas está bien, porque solo me interesa lo que sí ocurrió.» Es bueno porque piensa en lo que el INNER JOIN deja fuera.

**Mi revisión:** ______________________________________________

### 5.3 LEFT JOIN: encontrar lo que falta

Encuentra lo que falta en tu trabajo. 1) Escribe tres preguntas de tu área sobre cosas que no han ocurrido (clientes sin compra, productos sin movimiento, empleados sin capacitación, facturas sin pago). 2) Para cada una, identifica la tabla que quieres conservar completa y la tabla donde buscas la ausencia. 3) Escribe la consulta con LEFT JOIN e IS NULL de una de ellas. 4) Propón una acción concreta para la lista que obtendrías.

**Contraste:** Modelo: «1) Empleados sin curso de seguridad este año: conservo empleados; busco en capacitaciones. 2) Proveedores sin compras en 6 meses: conservo proveedores; busco en compras. 3) Productos sin ventas en el trimestre: conservo productos; busco en ventas. Consulta 1: SELECT e.nombre FROM empleados e LEFT JOIN capacitaciones k ON k.empleado_id = e.id AND k.curso = 'Seguridad' AND k.fecha >= '2026-01-01' WHERE k.id IS NULL; Acción: programar a esos empleados en la próxima sesión antes de la auditoría.» Es bueno porque la condición del curso está en el ON y la lista lleva a una acción.

**Mi revisión:** ______________________________________________

### 5.4 Varias tablas a la vez: JOIN con GROUP BY

Diseña un reporte que cruce tres tablas. 1) Escribe una pregunta de tu trabajo que necesite tres tablas. 2) Dibuja el camino de las llaves entre ellas (qué columna conecta con cuál). 3) Escribe la consulta con los JOIN, el GROUP BY y el ORDER BY. 4) Señala dónde podría multiplicarse el número de filas y cómo lo controlas. 5) Describe una comprobación rápida para confiar en el total.

**Contraste:** Modelo: «Pregunta: horas de capacitación por departamento. Camino: departamentos.id ← empleados.departamento_id; empleados.id ← asistencias.empleado_id. SELECT dp.nombre, SUM(a.horas) AS horas, COUNT(DISTINCT e.id) AS personas FROM departamentos dp JOIN empleados e ON e.departamento_id = dp.id JOIN asistencias a ON a.empleado_id = e.id GROUP BY dp.id, dp.nombre ORDER BY horas DESC; Multiplicación: cada empleado aparece una vez por asistencia, por eso cuento personas con DISTINCT. Comprobación: la suma de horas por departamento debe dar igual que SUM(horas) de toda la tabla de asistencias.» Es bueno porque prevé la multiplicación y cuadra.

**Mi revisión:** ______________________________________________

### Laboratorio — Conoce a tus clientes

Leticia quiere lanzar un programa de clientes frecuentes y reactivar a quienes no compran. Su sobrino Iván, que estudia administración, la ayuda y te pide que le expliques cada consulta para aprender.

**1.** Escena 1: Iván pregunta por qué el nombre del cliente no está en la tabla de pedidos «si sería más fácil».

Consigna: explícale en cinco líneas qué problema evita guardar solo el cliente_id y cómo JOIN recupera el nombre cuando se necesita.

**2.** Escena 2: Leticia quiere dar una tarjeta de cliente frecuente a quien tenga tres o más compras, pero no quiere premiar pedidos cancelados.

Consigna: escribe la consulta y explica por qué el filtro de cancelados va en WHERE y el de tres compras en HAVING.

**3.** Escena 3: Iván escribió un LEFT JOIN con WHERE p.estatus = 'entregado' para buscar clientes sin compras entregadas y la lista salió vacía.

Consigna: explícale qué pasó con las filas rellenadas con NULL y escribe la versión correcta.

**4.** Escena 4: Leticia pregunta en qué ciudades vende más para decidir dónde anunciarse.

Consigna: escribe la consulta por ciudad e indica qué dato adicional pedirías antes de decidir (por ejemplo, número de clientes o costo de envío) y por qué.


## 6. Subconsultas y reportes de negocio

### Reto · 90 minutos

Leticia te pide un informe de seis preguntas para su reunión con el banco, que evalúa darle un crédito. En 15 minutos aclara cada pregunta por escrito: ventas por mes, ticket promedio, ticket promedio por canal, productos estrella, clientes frecuentes y clientes dormidos. En 45 minutos escribe las seis consultas usando WITH, subconsultas o CASE donde convenga. En 20 minutos haz al menos tres comprobaciones (cuadres y revisiones a mano). En 10 minutos redacta el resumen para el banco con una frase de contexto por número.

**Entregable:** Seis consultas que funcionan, cada una con su pregunta aclarada en un comentario, tres comprobaciones documentadas y un resumen de una página con frases de contexto.

**Autoevaluación:** Revisa: cada pregunta aclara periodo, medida y exclusiones; las consultas que resumen dos veces usan WITH o subconsulta; los porcentajes usan decimales; las tres comprobaciones están documentadas con su resultado; y cada número del resumen dice qué incluye y de qué fecha es.

### 6.1 Subconsultas en WHERE: comparar contra otra consulta

Reemplaza números escritos a mano. 1) Piensa en un reporte o filtro de tu trabajo que use un número que cambia (un promedio, una meta calculada, la última fecha). 2) Escribe cómo se calcula ese número con una consulta. 3) Reescribe el filtro con una subconsulta. 4) Escribe otra subconsulta con IN que filtre usando una lista de otra tabla. 5) Explica qué error humano dejaría de ocurrir.

**Contraste:** Modelo: «Filtro actual: vendedores con ventas menores a 85 000 (el promedio de octubre, escrito a mano). Cálculo: SELECT AVG(total) FROM ventas_mes WHERE mes = '2026-11'. Nuevo filtro: WHERE total  1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS pct_recompra FROM por_cliente; Revisión: ejecuto solo la etapa 1 y veo que haya una fila por cliente y que la suma de n sea el total de pedidos.» Es bueno porque cada etapa se puede comprobar.

**Mi revisión:** ______________________________________________

### 6.3 Juntar resultados con UNION y armar reportes con CASE

Construye una tabla dinámica con SQL. 1) Piensa en un reporte que hoy haces con tabla dinámica en Excel. 2) Identifica las filas (el grupo), las columnas (los valores de una categoría) y la medida. 3) Escríbelo con GROUP BY y SUM(CASE …) por cada columna. 4) Agrega una columna de porcentaje. 5) Escribe un caso de tu trabajo donde UNION ALL te ayudaría a juntar datos de dos fuentes.

**Contraste:** Modelo: «Reporte: llamadas por agente con resultado. Filas: agente. Columnas: venta, interesado, no contestó. Medida: número de llamadas. SELECT agente, SUM(CASE WHEN resultado = 'venta' THEN 1 ELSE 0 END) AS ventas, SUM(CASE WHEN resultado = 'interesado' THEN 1 ELSE 0 END) AS interesados, SUM(CASE WHEN resultado = 'no_contesto' THEN 1 ELSE 0 END) AS sin_respuesta, ROUND(SUM(CASE WHEN resultado = 'venta' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS pct_cierre FROM llamadas GROUP BY agente; UNION ALL: juntar las llamadas del turno matutino y del vespertino, que están en dos tablas.» Es bueno porque reproduce un reporte real sin salir de SQL.

**Mi revisión:** ______________________________________________

### 6.4 De la pregunta de negocio a la consulta: un método

Aplica el método completo a una pregunta real. 1) Escribe una pregunta que te hayan hecho (o que harías) en tu trabajo. 2) Aclárala: periodo, medida, qué entra y qué no, decisión que apoya. 3) Lista las tablas y llaves. 4) Dibuja el resultado esperado con tres filas inventadas. 5) Escribe la consulta. 6) Describe dos comprobaciones y la frase de contexto con la que lo entregarías.

**Contraste:** Modelo: «Pregunta: ¿qué vendedores necesitan apoyo? Aclarada: vendedores con ventas del trimestre por debajo de 70 % de su meta, sin devoluciones, para decidir quién recibe capacitación. Tablas: vendedores (meta), ventas (vendedor_id, total, estatus). Resultado: una fila por vendedor con vendido, meta y avance %. Consulta: WITH v AS (SELECT vendedor_id, SUM(total) AS vendido FROM ventas WHERE estatus = 'pagada' AND fecha BETWEEN … GROUP BY vendedor_id) SELECT ve.nombre, v.vendido, ve.meta_trimestre, ROUND(v.vendido * 100.0 / ve.meta_trimestre, 1) AS avance FROM vendedores ve JOIN v ON v.vendedor_id = ve.id WHERE v.vendido Leticia solicitó un crédito para abrir una segunda tienda. El ejecutivo del banco, Ramiro, le pidió información de ventas del semestre y le advirtió que revisará que los números sean consistentes entre sí.

**1.** Escena 1: Ramiro pide «ventas del semestre». Leticia pregunta si debe incluir pedidos pendientes y cancelados.

Consigna: redacta qué número darías como venta del semestre, qué número aparte y la frase de contexto que acompañaría a cada uno.

**2.** Escena 2: Ramiro calcula el ticket promedio dividiendo la venta total entre el número de pedidos y le sale un número distinto al tuyo.

Consigna: explica qué podría causar la diferencia (cancelados, pendientes, pedidos sin detalle) y escribe la consulta que demuestra que los dos números cuadran cuando se usan los mismos filtros.

**3.** Escena 3: Ramiro quiere saber qué tan dependiente es el negocio de pocos clientes.

Consigna: escribe una consulta que muestre qué porcentaje de la venta viene de los 3 clientes que más compran y explica qué le dirías si el porcentaje fuera muy alto.

**4.** Escena 4: Leticia quiere entregar un archivo único con todos los números y un apartado de metodología.

Consigna: escribe la metodología en ocho renglones: fuentes, periodo, qué se excluyó, cómo se comprobó y fecha de corte.


## 7. Crear y modificar datos con cuidado

### Reto · 90 minutos

Leticia va a empezar a registrar a sus proveedores y sus compras en la base. En 20 minutos diseña en papel las tablas proveedores y compras con tipos y reglas. En 30 minutos escríbelas con CREATE TABLE, inserta tres proveedores y cinco compras en el laboratorio. En 25 minutos aplica el protocolo de cambio seguro a dos cambios: corregir el correo de un proveedor y borrar una compra capturada por error, ambos dentro de transacciones. En 15 minutos crea una vista para el contador con compras por proveedor y mes, sin datos de contacto.

**Entregable:** Dos CREATE TABLE con restricciones, los INSERT de prueba, dos cambios documentados con su SELECT previo y su transacción, y una vista para el contador.

**Autoevaluación:** Revisa: las tablas tienen llave primaria, datos obligatorios con NOT NULL y al menos un CHECK o UNIQUE justificado; los INSERT llevan lista de columnas; cada UPDATE y DELETE tiene WHERE, un SELECT previo y su conteo de filas esperado; y la vista no incluye datos personales.

### 7.1 CREATE TABLE: tipos de datos y reglas que protegen tu información

Diseña una tabla con reglas. 1) Elige una tabla que necesites en tu trabajo o negocio. 2) Escribe cada columna con su tipo de dato. 3) Para cada columna decide si es obligatoria, si puede repetirse, si tiene un valor por omisión y qué valores son válidos. 4) Escribe el CREATE TABLE completo. 5) Describe dos errores de captura que tu diseño ya no permitiría.

**Contraste:** Modelo: «Tabla: citas del consultorio. CREATE TABLE citas (id INTEGER PRIMARY KEY, paciente_id INTEGER NOT NULL REFERENCES pacientes(id), fecha TEXT NOT NULL, hora TEXT NOT NULL, motivo TEXT, estatus TEXT DEFAULT 'agendada' CHECK (estatus IN ('agendada', 'atendida', 'cancelada')), costo REAL CHECK (costo >= 0)); Errores que ya no pasan: una cita sin paciente o sin fecha, y un estatus escrito como «Atendida.» o «atend», que antes hacía imposible contar las citas atendidas.» Es bueno porque las reglas salen de problemas reales.

**Mi revisión:** ______________________________________________

### 7.2 INSERT: agregar datos nuevos

Prepara una carga de datos de prueba. 1) Usa la tabla que diseñaste en la lección anterior. 2) Escribe un INSERT de una fila con lista de columnas. 3) Escribe un INSERT de tres filas en una sola instrucción, incluyendo una con un dato opcional vacío. 4) Escribe un INSERT que a propósito viole una restricción y anota qué error esperas. 5) Explica cuándo en tu trabajo usarías INSERT en lugar del formulario del sistema.

**Contraste:** Modelo: «Tabla citas. 1) INSERT INTO citas (paciente_id, fecha, hora, motivo, costo) VALUES (12, '2026-12-15', '10:00', 'Limpieza', 650); 2) INSERT INTO citas (paciente_id, fecha, hora, motivo, costo) VALUES (3, '2026-12-15', '11:00', 'Revisión', 400), (8, '2026-12-15', '12:00', NULL, 400), (5, '2026-12-16', '09:00', 'Extracción', 1200); 3) Violación: INSERT con costo -100 → error por CHECK. 4) Lo usaría para cargar las citas de una agenda de papel en la base de prueba antes de pasarlas al sistema real.» Es bueno porque prueba las reglas a propósito.

**Mi revisión:** ______________________________________________

### 7.3 UPDATE y DELETE sin accidentes: WHERE siempre y transacciones

Escribe tu protocolo personal de cambios. 1) Piensa en un cambio de datos que podría tocarte (subir precios, dar de baja clientes, corregir un estatus). 2) Escribe el SELECT de prueba con su WHERE. 3) Anota cuántas filas esperas afectar y por qué. 4) Escribe el UPDATE o DELETE dentro de una transacción. 5) Escribe qué harías si el número de filas afectadas no coincide. 6) Escribe a quién avisarías antes y después del cambio.

**Contraste:** Modelo: «Cambio: dar de baja a los proveedores sin compras desde 2024. SELECT id, nombre FROM proveedores WHERE id NOT IN (SELECT proveedor_id FROM compras WHERE fecha >= '2024-01-01' AND proveedor_id IS NOT NULL); Espero 14 filas (lo revisé con compras). BEGIN; UPDATE proveedores SET activo = 0 WHERE id NOT IN (…mismo WHERE…); Si dice 14 filas: COMMIT. Si dice otro número: ROLLBACK y reviso el WHERE. Aviso antes a la jefa de compras y después le mando la lista de los 14.» Es bueno porque usa baja lógica, transacción y comprobación.

**Mi revisión:** ______________________________________________

### 7.4 Seguridad y datos personales: permisos, vistas e inyección SQL

Haz un mapa de riesgos de tus datos. 1) Elige una base o archivo con datos de personas que uses en tu trabajo. 2) Enumera qué columnas son datos personales y cuáles son sensibles para el negocio (costos, sueldos). 3) Escribe qué personas o áreas necesitan acceso y a qué columnas. 4) Diseña una vista para el área que más pide información. 5) Escribe tres reglas de manejo de datos que propondrías a tu equipo.

**Contraste:** Modelo: «Base: clientes de una aseguradora. Datos personales: nombre, celular, domicilio, fecha de nacimiento. Sensibles para el negocio: primas y comisiones. Accesos: ventas (nombre, póliza, vencimiento), cobranza (nombre, celular, saldo), dirección (totales, sin nombres). Vista para ventas: CREATE VIEW renovaciones AS SELECT nombre, poliza, fecha_vencimiento FROM polizas WHERE fecha_vencimiento don Fermín, de 63 años, le pidió a Leticia llevar el registro de proveedores en la misma base y le advirtió: «nada de borrar cosas sin dejar rastro». Además, la nueva vendedora necesita consultar precios desde su celular.

**1.** Escena 1: Don Fermín pide que ningún proveedor quede sin nombre y que no se repitan correos.

Consigna: escribe el CREATE TABLE de proveedores con esas reglas y explica qué hará la base si alguien intenta capturar un correo repetido.

**2.** Escena 2: Leticia quiere borrar la engrapadora porque el proveedor la descontinuó. Don Fermín se opone porque aparece en ventas pasadas.

Consigna: explica la diferencia entre borrar (DELETE) y dar de baja (UPDATE activo = 0) y escribe la instrucción que recomiendas.

**3.** Escena 3: Al cancelar un pedido también hay que devolver las piezas al inventario. Un día se hizo uno de los dos cambios y el otro no.

Consigna: escribe los dos cambios dentro de una transacción y explica qué garantiza BEGIN … COMMIT.

**4.** Escena 4: La nueva vendedora pide la contraseña de la base «para ver precios en su celular».

Consigna: redacta la respuesta de Leticia y la vista que le darías, explicando qué columnas dejaste fuera y por qué.


## 8. SQL en el trabajo real y proyecto final

### Reto · 90 minutos

Prepara la entrega de tu proyecto final. En 20 minutos elige la pregunta de negocio central para Papelería Colibrí (por ejemplo, cómo crecer en el segundo semestre) y escribe las cuatro preguntas secundarias que la responden. En 40 minutos escribe y prueba todas las consultas en el proyecto final de este módulo. En 20 minutos documenta las comprobaciones y escribe las conclusiones. En 10 minutos revisa todo con la lista de calidad de la lección 3 y prepara la versión para tu portafolio.

**Entregable:** Un documento de portafolio con la pregunta central, cuatro preguntas secundarias, sus consultas comentadas, resultados, comprobaciones y una conclusión de media página con recomendaciones.

**Autoevaluación:** Revisa: la pregunta central lleva a una decisión; cada pregunta secundaria tiene periodo, medida y exclusiones; todas las consultas funcionan y están comentadas; hay al menos dos cuadres documentados; y la conclusión propone acciones concretas apoyadas en los datos.

### 8.1 Del navegador a tu computadora: herramientas, conexión y tus datos de Excel

Prepara tu entorno de práctica personal. 1) Elige la herramienta que instalarás y explica por qué (sistema de tu empresa, facilidad, tu computadora). 2) Elige una hoja de Excel de tu trabajo o personal que te gustaría consultar con SQL. 3) Escribe la lista de limpieza que le harás antes de importarla. 4) Escribe tres consultas que harías el primer día con esos datos. 5) Anota qué datos personales tiene la hoja y cómo los vas a proteger.

**Contraste:** Modelo: «Herramienta: DB Browser for SQLite, porque es gratuita y no necesito servidor. Hoja: control de gastos de la casa de 2025 y 2026. Limpieza: encabezados fecha, concepto, categoria, monto, forma_pago; quitar la fila de total; fechas en AAAA-MM-DD; montos sin signo de pesos. Consultas: gasto por categoría y mes; los 10 gastos más grandes; meses donde gasté más que el promedio. Datos personales: no tiene de terceros, pero el archivo queda en mi computadora con contraseña y no lo subo a servicios públicos.» Es bueno porque es un plan concreto y realista.

**Mi revisión:** ______________________________________________

### 8.2 SQL con inteligencia artificial: pedir, leer y verificar

Escribe tu guía para trabajar SQL con IA. 1) Redacta una instrucción (prompt) para pedir una consulta de tu trabajo, con sistema, estructura de tablas inventada o real sin datos, pregunta aclarada y forma del resultado. 2) Escribe la lista de verificación que aplicarás a lo que te devuelva. 3) Anota tres datos que nunca pegarías en una IA pública. 4) Describe en qué casos preferirías escribir la consulta tú mismo.

**Contraste:** Modelo: «Prompt: Uso MySQL 8. Tablas: socios(id, nombre, sucursal_id, fecha_alta), membresias(id, socio_id, inicio, fin, estatus), sucursales(id, nombre). Necesito: membresías activas hoy por sucursal; una fila por sucursal con nombre y número de socios distintos con membresía vigente; excluye estatus cancelada. Explica la consulta línea por línea. Verificación: columnas existen; ON por socio_id y sucursal_id; COUNT(DISTINCT socio_id); filtro de fechas y estatus; cuadre contra socios activos totales; revisar una sucursal a mano. Nunca pego: nombres o celulares de socios, pagos individuales, contraseñas. La escribo yo: cuando la consulta es corta o cuando el error sería caro (cambios de datos).» Es bueno porque es reutilizable.

**Mi revisión:** ______________________________________________

### 8.3 Consultas rápidas y fáciles de mantener: índices, estilo y funciones de ventana

Revisa una consulta como lo haría un experto. 1) Elige la consulta más larga que hayas escrito en este diplomado o en tu trabajo. 2) Revisa: ¿pide solo las columnas necesarias?, ¿filtra pronto?, ¿usa funciones sobre columnas filtradas?, ¿está comentada?, ¿se lee por etapas? 3) Reescríbela aplicando al menos tres mejoras. 4) Escribe qué columnas sugerirías indexar si la tabla fuera enorme y por qué. 5) Imagina una pregunta de ranking de tu trabajo y escríbela con RANK() OVER.

**Contraste:** Modelo: «Consulta original: ventas por vendedor del trimestre con SELECT *, filtro strftime('%m', fecha) IN ('07','08','09') y sin comentarios. Mejoras: 1) solo vendedor, fecha y total; 2) fecha >= '2026-07-01' AND fecha Leticia va a decidir con su familia si abre una segunda tienda o invierte en vender más en línea. Te pide un diagnóstico completo con los datos del semestre y una recomendación. Este es tu proyecto final: cada parte retoma lo que aprendiste.

**1.** Parte 1 — Retoma los módulos 1 y 2: Leticia pregunta si puede confiar en los datos para tomar una decisión tan grande.

Tu entrega: escribe un diagnóstico de calidad de datos de media página (tablas, filas, datos faltantes y su impacto) con las consultas que lo respaldan y dos acciones para mejorar la captura.

**2.** Parte 2 — Retoma los módulos 3 y 4: la familia discute si la venta en línea «de verdad vende» o solo da trabajo.

Tu entrega: presenta pedidos, importe y ticket por canal y por mes, con una tabla resumen, un cuadre contra el total y tres observaciones.

**3.** Parte 3 — Retoma los módulos 5 y 6: Leticia quiere saber qué vender más en la nueva tienda o en línea.

Tu entrega: presenta importe y margen por categoría, productos estrella, productos sin venta y clientes dormidos, y explica qué harías con cada lista.

**4.** Parte 4 — Retoma los módulos 7 y 8: hay que dejar todo listo para que el negocio siga midiendo sin ti.

Tu entrega: escribe la recomendación final (segunda tienda, más inversión en línea o una opción intermedia) apoyada en tus datos, la vista o vistas que dejas creadas, la bitácora de cambios y tu lista de verificación de calidad.


## Fuentes y lecturas recomendadas

- Beaulieu, A. (2020). Learning SQL: Generate, manipulate, and retrieve data (3.ª ed.). O'Reilly Media.
- Chamberlin, D. D. y Boyce, R. F. (1974). SEQUEL: A structured English query language. En Proceedings of the 1974 ACM SIGFIDET Workshop on Data Description, Access and Control (pp. 249-264). ACM. https://doi.org/10.1145/800296.811515
- Codd, E. F. (1970). A relational model of data for large shared data banks. Communications of the ACM, 13(6), 377-387. https://doi.org/10.1145/362384.362685
- Date, C. J. (2001). Introducción a los sistemas de bases de datos (7.ª ed.). Pearson Educación.
- Elmasri, R. y Navathe, S. B. (2007). Fundamentos de sistemas de bases de datos (5.ª ed.). Pearson Addison Wesley.
- International Organization for Standardization. (2023). ISO/IEC 9075-1:2023 Information technology — Database languages SQL — Part 1: Framework (SQL/Framework). ISO.
- Karwin, B. (2010). SQL antipatterns: Avoiding the pitfalls of database programming. Pragmatic Bookshelf.
- Ley Federal de Protección de Datos Personales en Posesión de los Particulares. (2025, 20 de marzo). Diario Oficial de la Federación. https://www.diputados.gob.mx/LeyesBiblio/pdf/LFPDPPP.pdf
- Molinaro, A. y de Graaf, R. (2020). SQL cookbook (2.ª ed.). O'Reilly Media.
- OWASP Foundation. (s. f.). SQL injection prevention cheat sheet. https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
- PostgreSQL Global Development Group. (s. f.). PostgreSQL documentation. https://www.postgresql.org/docs/
- Silberschatz, A., Korth, H. F. y Sudarshan, S. (2014). Fundamentos de bases de datos (6.ª ed.). McGraw-Hill.
- SQLite Consortium. (s. f.). SQL as understood by SQLite. https://www.sqlite.org/lang.html
