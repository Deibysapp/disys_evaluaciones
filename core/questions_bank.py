BANCO_PREGUNTAS = {
    # =========================================================================
    # 01. ADMINISTRADOR DE VENTAS (CJS-ADV) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "01_ADMINISTRADOR_DE_VENTAS": {
        "codigo": "CJS-ADV",
        "titulo": "EVALUACIÓN PSICOTÉCNICA SITUACIONAL EN ADMINISTRACIÓN DE VENTAS Y ANALÍTICA",
        "instrucciones": "Lea con atención cada situación laboral y comercial. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de proceder en oficina; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "A las 8:30 a.m. el sistema no sincronizó las ventas de dos rutas foráneas del día anterior y la Gerencia exige el reporte matutino a las 9:00 a.m.:",
                "opciones": {
                    "A": "Emite el reporte a las 9:00 a.m. con las rutas sincronizadas y envía un alcance en la tarde cuando Sistemas resuelva.",
                    "B": "Solicita a Gerencia posponer la reunión matutina hasta que Sistemas sincronice el 100% de la data oficial.",
                    "C": "Pide a los supervisores los totales por WhatsApp y los suma manualmente al cierre oficial sin notas adicionales.",
                    "D": "Extrae data preliminar de contingencia, abre ticket prioritario a Sistemas y publica el informe puntual con la salvedad."
                }
            },
            2: {
                "enunciado": "Un supervisor le pide reasignar manualmente una factura del día 1 al cierre del mes anterior para que un buen vendedor no pierda su escala de comisiones:",
                "opciones": {
                    "A": "Le indica que lo consulte con Gerencia de Ventas y, si le envían autorización por correo, ejecuta el ajuste.",
                    "B": "Rechaza el ajuste explicando la política de corte contable y mantiene el cierre exacto según facturación liquidada.",
                    "C": "Mantiene el cierre contable intacto, pero lleva una hoja paralela de comisiones para compensarle la diferencia luego.",
                    "D": "Aplica el ajuste por única vez dado que el pedido sí se tomó el último día del mes y solo se retrasó facturación."
                }
            },
            3: {
                "enunciado": "Al auditar el maestro de clientes, detecta 80 códigos con RIF duplicados o direcciones desactualizadas que distorsionan la cobertura:",
                "opciones": {
                    "A": "Cruza la data con cobranzas y supervisores, bloquea duplicados sin saldo y coordina la actualización con soporte físico.",
                    "B": "Inactiva de inmediato los 80 códigos duplicados para limpiar las métricas de cobertura y espera a que ventas reclame.",
                    "C": "Envía el listado a los supervisores de ruta para que cada vendedor corrija sus clientes cuando tenga oportunidad.",
                    "D": "Crea un filtro en sus reportes de Excel para excluir los duplicados sin alterar la base de datos del sistema."
                }
            },
            4: {
                "enunciado": "Respecto a su precisión y manejo de grandes volúmenes de datos en cierres comerciales:",
                "opciones": {
                    "A": "Prefiero validar las cifras directamente con los supervisores antes de publicar para evitar cuestionamientos en reunión.",
                    "B": "En cierres extensos he sentido desgaste mental, pero aplico doble validación de fórmulas antes de emitir cualquier reporte.",
                    "C": "Jamás en toda mi trayectoria profesional he cometido un error en una fórmula, celda o tabla dinámica.",
                    "D": "Cuando manejo hojas muy complejas prefiero trabajarlas solo para evitar que otros alteren mis vínculos de cálculo."
                }
            },
            5: {
                "enunciado": "Al cruzar ventas contra inventario, detecta que un producto en promoción se vendió un 20% por encima del stock físico disponible en almacén:",
                "opciones": {
                    "A": "Notifica a Almacén para que despache por orden de llegada de los pedidos hasta agotar existencia y anule el resto.",
                    "B": "Propone priorizar el despacho completo a los clientes mayoristas clave y reprogramar a los comercios pequeños.",
                    "C": "Espera al corte de la tarde para ver si ingresa una reposición de proveedor antes de alarmar al equipo de ventas.",
                    "D": "Alerta de inmediato a Almacén y Gerencia de Ventas para frenar la toma de pedidos y acordar una asignación prorrateada."
                }
            },
            6: {
                "enunciado": "Un asesor reclama que el tablero de cobranzas no le acreditó un pago de un cliente clave, afectando su indicador semanal:",
                "opciones": {
                    "A": "Le explica que el tablero refleja exactamente lo que carga Cobranzas y lo remite directamente con esa analista.",
                    "B": "Verifica la fecha del comprobante y le adelanta el crédito en el tablero comercial mientras el banco confirma el abono.",
                    "C": "Solicita la referencia, valida la liquidación real con Cobranzas y, de confirmarse, rectifica el tablero con trazabilidad.",
                    "D": "Le pide esperar al cierre de mes, donde normalmente se concilian todas las diferencias bancarias pendientes."
                }
            },
            7: {
                "enunciado": "Consolidar manualmente los reportes diarios de ventas por ruta le consume 3 horas cada mañana, retrasando otros análisis:",
                "opciones": {
                    "A": "Propone a la gerencia entregar el reporte consolidado al mediodía para garantizar mayor exactitud en la revisión.",
                    "B": "Diseña y valida una plantilla automatizada (Power Query/macros) para reducir la extracción a minutos y liberar tiempo.",
                    "C": "Solicita apoyo de un asistente administrativo para dividirse la carga manual de los archivos por sucursal.",
                    "D": "Simplifica el reporte eliminando el detalle por SKU y dejando solo el total vendido por ruta para salir más rápido."
                }
            },
            8: {
                "enunciado": "En plena reunión comercial, un supervisor cuestiona en tono duro la veracidad de su reporte de efectividad de visitas frente a la Gerencia:",
                "opciones": {
                    "A": "Mantiene la calma y proyecta las trazas GPS, horas de pedido y registros del sistema para sustentar cada cifra.",
                    "B": "Propone revisar el caso en privado al terminar la reunión para no generar tensión frente al resto del equipo.",
                    "C": "Reconoce que el sistema móvil a veces tiene fallas de señal y ofrece recalcular la ruta del supervisor esa tarde.",
                    "D": "Le solicita al supervisor que muestre sus propios registros en ese instante para demostrar quién tiene la razón."
                }
            },
            9: {
                "enunciado": "Sobre el manejo de errores o desfases detectados después de publicar un indicador gerencial:",
                "opciones": {
                    "A": "Nunca en ninguno de mis empleos anteriores he tenido dudas ni errores al presentar indicadores a la alta gerencia.",
                    "B": "Si el desfase es menor al 1%, lo corrijo silenciosamente en el siguiente corte semanal para no restar credibilidad.",
                    "C": "Al detectar un error involuntario, emito la rectificación de inmediato explicando la causa a los involucrados.",
                    "D": "Valido primero si el error vino de un archivo mal enviado por otra área antes de decidir si debo reenviar el reporte."
                }
            },
            10: {
                "enunciado": "Gerencia Comercial le pide proyectar la demanda de compras para el próximo trimestre en un mercado con alta variación de precios:",
                "opciones": {
                    "A": "Toma el promedio de ventas de los últimos tres meses y le suma un 10% estándar de crecimiento para cubrir imprevistos.",
                    "B": "Pide a cada supervisor que estime cuánto venderá su zona y consolida esas cifras como proyección oficial de compras.",
                    "C": "Usa únicamente el historial del mismo trimestre del año anterior para respetar el comportamiento estacional exacto.",
                    "D": "Cruza historial estacional por categoría, rotación por canal y tendencia reciente, generando escenarios con margen de desvío."
                }
            },
            11: {
                "enunciado": "Varios vendedores piden crear de urgencia 5 códigos de clientes nuevos para facturar hoy, pero faltan copias del RIF vigente:",
                "opciones": {
                    "A": "Crea los códigos de forma provisional para facturar de contado hoy y les da 48 horas para consignar los recaudos.",
                    "B": "Detiene la creación hasta que entreguen la carpeta física completa en oficina, sin excepciones.",
                    "C": "Indica exactamente qué recaudos faltan, recibe copia digital verificable en el portal fiscal y procesa según manual.",
                    "D": "Consulta al Gerente de Ventas si autoriza facturar esos pedidos bajo un código genérico de ventas de contado."
                }
            },
            12: {
                "enunciado": "Debe presentar un informe de rentabilidad por canal (mayoristas, supermercados, bodegas), pero los costos de flete por zona están incompletos:",
                "opciones": {
                    "A": "Presenta el margen bruto por canal (venta menos costo de producto) aclarando que los fletes no están incluidos aún.",
                    "B": "Concilia los costos disponibles con Logística, prorratea técnicamente los fletes con base verificable y presenta margen neto.",
                    "C": "Solicita reprogramar la presentación dos días hasta que Contabilidad cierre el 100% de las facturas de transporte.",
                    "D": "Aplica un porcentaje histórico fijo de flete igual para todos los canales para poder mostrar un estimado rápido."
                }
            },
            13: {
                "enunciado": "Un asesor con quien tiene buena relación le pide ver el listado de clientes y volúmenes de otro compañero para 'tomar ideas' en un concurso:",
                "opciones": {
                    "A": "Le niega el acceso con cortesía recordando que la data individual es confidencial y solo accesible a supervisión.",
                    "B": "Le comenta de manera general qué categorías están rotando más en la zona sin mostrarle nombres de clientes ni montos.",
                    "C": "Le sugiere que solicite esos datos directamente a su supervisor si considera que le ayudan a mejorar su gestión.",
                    "D": "Le muestra el ranking porcentual del equipo sin detallar códigos de clientes para motivar una competencia sana."
                }
            },
            14: {
                "enunciado": "En relación con los requerimientos de análisis fuera de cronograma que solicitan las jefaturas comerciales:",
                "opciones": {
                    "A": "He tenido diferencias de enfoque sobre cómo medir un KPI, pero siempre las resolvimos revisando la fuente de datos.",
                    "B": "Suelo pedir que los requerimientos especiales se soliciten con 48 horas de antelación para no afectar mis rutinas.",
                    "C": "A veces los gerentes piden métricas que el sistema no captura bien, por lo que prefiero mantener los reportes estándar.",
                    "D": "En todos mis trabajos anteriores tuve jefes comerciales absolutamente perfectos con los que jamás tuve ninguna diferencia."
                }
            },
            15: {
                "enunciado": "Un producto estratégico muestra buen volumen total de facturación, pero los supervisores reportan que no se ve en los anaqueles minoristas:",
                "opciones": {
                    "A": "Verifica que el volumen facturado coincida con las salidas de almacén para descartar un error de carga en el sistema.",
                    "B": "Solicita a los supervisores un censo fotográfico de calle antes de emitir conclusiones desde oficina.",
                    "C": "Desglosa la facturación por tipo de cliente y detecta concentración en pocos mayoristas, alertando la caída de distribución numérica.",
                    "D": "Revisa el reporte de devoluciones del mes para validar si el producto está siendo rechazado por los bodegueros."
                }
            },
            16: {
                "enunciado": "A las 5:45 p.m. del cierre de mes, Gerencia pide terminar esa misma noche el consolidado de comisiones porque Nómina cierra a primera hora:",
                "opciones": {
                    "A": "Envía el corte preliminar con las cifras cargadas hasta las 5:30 p.m. para ajustar cualquier diferencia en la siguiente quincena.",
                    "B": "Propone adelantar el trabajo desde casa más tarde y enviarlo por correo antes de las 8:00 a.m. del día siguiente.",
                    "C": "Explica que revisar comisiones con apuro genera errores y pide a Nómina dos horas adicionales la mañana siguiente.",
                    "D": "Asume la extensión horaria, audita los indicadores de liquidación y entrega el consolidado exacto esa misma noche."
                }
            },
            17: {
                "enunciado": "Al revisar el maestro de clientes, detecta 25 comercios asignados a rutas que no corresponden a su ubicación geográfica real:",
                "opciones": {
                    "A": "Reordena la asignación territorial en el sistema previa validación con supervisores para optimizar traslados y cobertura.",
                    "B": "Reasigna automáticamente los clientes por coordenadas GPS en el sistema y notifica el cambio por correo al equipo.",
                    "C": "Mantiene la asignación actual en los clientes que compran bien para no afectar la relación comercial con su vendedor.",
                    "D": "Envía el mapa de cruces a la Gerencia de Ventas para que decida si conviene moverlos en el próximo trimestre."
                }
            },
            18: {
                "enunciado": "Se cae el internet de la oficina a mediodía justo cuando deben procesarse los pedidos de las rutas foráneas para el despacho de la tarde:",
                "opciones": {
                    "A": "Notifica a Sistemas y a Ventas que el procesamiento queda pausado hasta que se restablezca el enlace principal.",
                    "B": "Activa contingencia autorizada (datos móviles corporativos o plantilla local) para capturar pedidos sin frenar despacho.",
                    "C": "Pide a los vendedores que envíen sus pedidos por mensaje de texto al almacén para que vayan armando la carga.",
                    "D": "Traslada el procesamiento al día siguiente priorizando esas rutas a primera hora para evitar errores de digitación."
                }
            },
            19: {
                "enunciado": "Respecto al manejo de listas de costos, márgenes comerciales y descuentos especiales:",
                "opciones": {
                    "A": "Comparto los márgenes por categoría con los vendedores para que entiendan qué productos les conviene empujar más.",
                    "B": "Jamás en toda mi vida he sentido la mínima curiosidad por revisar un dato o archivo que no me corresponda.",
                    "C": "Custodio costos y escalas de descuento con reserva estricta, compartiendo solo la información autorizada por nivel.",
                    "D": "Guardo las listas de costos en carpetas compartidas de la red interna para que Gerencia y Compras accedan rápido."
                }
            },
            20: {
                "enunciado": "Un supervisor reporta 100% de cobertura semanal, pero al cruzar la data usted ve que un 15% fueron pedidos telefónicos y no visitas presenciales:",
                "opciones": {
                    "A": "Los cuenta dentro de la cobertura total porque finalmente generaron facturación efectiva para la empresa.",
                    "B": "Descuenta ese 15% directamente del reporte sin avisar al supervisor para que aparezca el 85% real en reunión.",
                    "C": "Desglosa en el tablero ambos indicadores por separado (cobertura presencial vs. telefónica) para dar visibilidad exacta.",
                    "D": "Le advierte en privado al supervisor que esta vez pasará el dato, pero la próxima semana solo contará visitas GPS."
                }
            },
            21: {
                "enunciado": "Gerencia le pide diseñar un nuevo tablero (Dashboard) diario para que los supervisores monitoreen a su fuerza de ventas:",
                "opciones": {
                    "A": "Envía la base de datos completa en Excel con filtros activados para que cada supervisor arme las vistas que prefiera.",
                    "B": "Diseña un tablero muy completo con más de 25 indicadores técnicos y fórmulas avanzadas para cubrir cada detalle.",
                    "C": "Reutiliza el reporte mensual tradicional actualizándolo todos los días para no cambiar el formato al que están acostumbrados.",
                    "D": "Estructura un tablero visual y práctico centrado en KPIs accionables (volumen, activación, cobranza, efectividad)."
                }
            },
            22: {
                "enunciado": "Al consolidar las devoluciones del mes, detecta un aumento sostenido de rechazos por 'producto próximo a vencer' en dos marcas específicas:",
                "opciones": {
                    "A": "Incluye la cifra en la tabla general de devoluciones mensual para que cada área revise su parte en la reunión.",
                    "B": "Elabora un análisis focalizado por marca, lote y ruta, y alerta a Ventas y Almacén para activar acciones preventivas.",
                    "C": "Solicita a los supervisores que instruyan a los vendedores a no aceptar devoluciones por fecha corta sin autorización.",
                    "D": "Revisa si las notas de crédito están bien aplicadas contablemente, ya que la rotación física es tarea de Almacén."
                }
            },
            23: {
                "enunciado": "Un vendedor nuevo en su primera semana comete errores repetidos al cargar pedidos en la aplicación móvil, generando reprocesos:",
                "opciones": {
                    "A": "Le brinda soporte paciente, le explica el flujo paso a paso y le entrega una guía rápida para asegurar su autonomía.",
                    "B": "Le corrige los pedidos manualmente durante el primer mes mientras el vendedor se adapta a la calle.",
                    "C": "Notifica a su supervisor inmediato para que sea él quien lo reentrene en el uso de la herramienta comercial.",
                    "D": "Le devuelve los pedidos con error sin procesar para que él mismo los vuelva a cargar y aprenda con la práctica."
                }
            },
            24: {
                "enunciado": "Sobre el manejo de la presión en los días de cierre comercial con múltiples áreas pidiendo cifras a la vez:",
                "opciones": {
                    "A": "Cierro el chat y el correo durante dos horas para poder concentrarme en los cálculos sin interrupciones.",
                    "B": "He sentido alta presión en días de cierre, pero priorizo entregables críticos y mantengo el rigor en los datos.",
                    "C": "Poseo un control emocional absoluto; jamás ninguna presión de cierre ni urgencia me ha generado tensión.",
                    "D": "Atiendo primero las solicitudes de quien más insiste para ir despejando rápido los pendientes de la bandeja."
                }
            },
            25: {
                "enunciado": "Detecta que la lista de precios activa en el sistema de ventas tiene un 4% de diferencia frente a la lista aprobada por Gerencia General:",
                "opciones": {
                    "A": "Corrige de inmediato los precios en el sistema para detener la pérdida de margen y luego avisa por correo.",
                    "B": "Espera al corte del mediodía para verificar cuántos pedidos se vieron afectados antes de notificar a Gerencia.",
                    "C": "Avisa a los vendedores por WhatsApp que ajusten manualmente el cálculo mientras Sistemas revisa la carga.",
                    "D": "Frena preventivamente la facturación afectada, envía el comparativo a Gerencia y aplica la lista formalmente avalada."
                }
            },
            26: {
                "enunciado": "Se implementa un nuevo módulo de auditoría de rutas y la Gerencia le pide capacitar a los supervisores de ventas:",
                "opciones": {
                    "A": "Graba un video corto explicando los botones principales y lo comparte en el grupo junto al manual en PDF.",
                    "B": "Da una inducción general en reunión y queda a disposición por teléfono para resolver dudas puntuales después.",
                    "C": "Capacita primero al supervisor con más afinidad tecnológica para que él replique el conocimiento al resto.",
                    "D": "Prepara una sesión práctica con casos reales de sus propias rutas y acompaña sus primeras consultas en el módulo."
                }
            },
            27: {
                "enunciado": "En la auditoría semanal observa recibos provisionales manuales de cobranza que llevan más de 72 horas sin ingresar al sistema:",
                "opciones": {
                    "A": "Llama directamente a los vendedores involucrados para recordarles que deben liquidar esos recibos cuanto antes.",
                    "B": "Emite alerta formal con relación de recibos pendientes a Cobranzas y Supervisión para auditar custodia de fondos.",
                    "C": "Espera al cierre de la semana bancaria porque muchas transferencias y depósitos tardan en reflejarse en caja.",
                    "D": "Anota la observación en su archivo personal de auditoría para ver si el patrón se repite el mes siguiente."
                }
            },
            28: {
                "enunciado": "Gerencia lo convoca a participar activamente en la reunión semanal de resultados con toda la fuerza de ventas:",
                "opciones": {
                    "A": "Prepara el análisis por ruta, expone desvíos con datos claros y propone acciones concretas basadas en indicadores.",
                    "B": "Presenta las láminas de resultados numéricos y deja que el Gerente de Ventas saque las conclusiones comerciales.",
                    "C": "Entrega las tablas impresas antes de la reunión y participa solo si algún supervisor tiene dudas sobre las fórmulas.",
                    "D": "Resalta principalmente los logros positivos del equipo para mantener la motivación y envía los desvíos por correo."
                }
            },
            29: {
                "enunciado": "Respecto al reconocimiento profesional cuando otro analista del área recibe elogios de la Dirección:",
                "opciones": {
                    "A": "Nunca en mi vida profesional he sentido la más mínima molestia, comparación ni recelo ante el éxito de un colega.",
                    "B": "A veces he sentido sana competencia ante el buen trabajo de otros, lo que me impulsa a mejorar mis propios modelos.",
                    "C": "Evalúo si su área tiene menos carga operativa que la mía antes de comparar nuestros resultados.",
                    "D": "Me concentro estrictamente en mis entregables sin prestar mayor atención a los reconocimientos ajenos."
                }
            },
            30: {
                "enunciado": "Presidencia le encomienda liderar la integración automatizada entre la app de pedidos y el sistema administrativo:",
                "opciones": {
                    "A": "Delega la parte técnica al equipo de Sistemas y se limita a revisar el resultado final cuando el módulo esté listo.",
                    "B": "Pone en marcha la integración de inmediato con una ruta real para detectar y corregir errores sobre la marcha.",
                    "C": "Levanta requerimientos por área, coordina pruebas piloto de consistencia con Sistemas y valida la transición limpia.",
                    "D": "Mantiene ambos sistemas corriendo en paralelo indefinidamente por seguridad hasta que nadie reporte fallas."
                }
            }
        }
    },

    # =========================================================================
    # 02. ADMINISTRADORA (CJS-ADM) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "02_ADMINISTRADORA": {
        "codigo": "CJS-ADM",
        "titulo": "EVALUACIÓN PSICOTÉCNICA SITUACIONAL EN GESTIÓN ADMINISTRATIVA Y FINANCIERA",
        "instrucciones": "Lea atentamente cada situación gerencial y administrativa. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de actuar; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "A las 8:15 a.m. Cobranzas pide los estados de cuenta para liberar pedidos retenidos, pero el portal bancario corporativo está caído:",
                "opciones": {
                    "A": "Le indica a Cobranzas que libere solo a los clientes VIP con soporte de captura y concilie cuando vuelva el portal.",
                    "B": "Consulta saldos por canales alternos autorizados (banca móvil/ejecutivo) y emite un corte preliminar verificado.",
                    "C": "Pausa la liberación de pedidos retenidos hasta que el banco restablezca el portal para evitar errores de saldo.",
                    "D": "Solicita al área de Sistemas que revise la red interna mientras espera que el banco normalice la plataforma."
                }
            },
            2: {
                "enunciado": "En la conciliación bancaria de cierre detecta un débito no identificado por un monto relevante sin orden de pago asociada:",
                "opciones": {
                    "A": "Lo registra temporalmente en una cuenta transitoria por aclarar para no retrasar el cierre mensual y lo revisa el lunes.",
                    "B": "Inicia el reclamo formal con el banco, rastrea el origen del movimiento y frena el cierre de esa cuenta hasta aclararlo.",
                    "C": "Consulta con Tesorería y, si confirman que no fue un pago propio, lo reclasifica como comisión bancaria extraordinaria.",
                    "D": "Cierra el balance con la diferencia abierta anexando una nota al pie para que Contabilidad la ajuste después."
                }
            },
            3: {
                "enunciado": "Un proveedor estratégico exige pago inmediato o suspenderá despachos clave, pero el flujo de caja del día está comprometido para la nómina:",
                "opciones": {
                    "A": "Resguarda la nómina, negocia un abono parcial respaldado por cobranzas del día y eleva el escenario a Presidencia.",
                    "B": "Paga al proveedor para evitar quiebre de stock comercial y difiere el pago de nómina 24 horas avisando al personal.",
                    "C": "Divide los fondos disponibles a partes iguales entre nómina y proveedor para cumplir parcialmente con ambos compromisos.",
                    "D": "Pide al proveedor esperar hasta la semana entrante sin ofrecer abono parcial para no comprometer la liquidez."
                }
            },
            4: {
                "enunciado": "Respecto a su desempeño y manejo de presión durante cierres contables y auditorías exigentes:",
                "opciones": {
                    "A": "Prefiero asumir personalmente las conciliaciones críticas para evitar que errores de terceros retrasen el cierre.",
                    "B": "He sentido tensión en cierres exigentes, pero mantengo la serenidad, el orden prioritario y el rigor numérico.",
                    "C": "Jamás en toda mi trayectoria profesional he sentido estrés, preocupación ni fatiga ante una auditoría.",
                    "D": "Cuando se acumulan cierres simultáneos, priorizo cumplir la fecha límite aunque deba afinar detalles después."
                }
            },
            5: {
                "enunciado": "Al revisar la cartelera fiscal nota que la solvencia municipal vence en 48 horas y aún faltan recaudos por consignar:",
                "opciones": {
                    "A": "Asigna a un asistente para que reúna los papeles durante la semana y tramite la renovación apenas esté todo listo.",
                    "B": "Paga un servicio de gestoría externa rápida sin exigir factura fiscal para evitar el riesgo de una multa municipal.",
                    "C": "Solicita una prórroga informal en la Alcaldía mientras Contabilidad termina de cuadrar los libros pendientes.",
                    "D": "Activa la recopilación urgente de recaudos, cancela tributos pendientes y tramita la constancia formal en proceso."
                }
            },
            6: {
                "enunciado": "Existen roces constantes entre Ventas y Cobranzas por pedidos bloqueados debido a pagos que aún no han sido conciliados:",
                "opciones": {
                    "A": "Establece que los pedidos urgentes de clientes antiguos se liberen con aval del supervisor de ventas mientras se concilia.",
                    "B": "Respalda estrictamente a Cobranzas manteniendo los bloqueos sin excepción para disciplinar a la fuerza comercial.",
                    "C": "Reúne a ambas áreas, audita las cuentas en disputa y fija un protocolo diario de corte y validación bancaria.",
                    "D": "Pide a los vendedores que envíen los comprobantes directamente a su correo para agilizar las aprobaciones."
                }
            },
            7: {
                "enunciado": "Al auditar la caja chica de una sucursal encuentra recibos de gastos personales no autorizados de un coordinador de confianza:",
                "opciones": {
                    "A": "Le solicita en privado que reponga el dinero esa misma semana y cierra el incidente sin escalarlo a Dirección.",
                    "B": "Levanta el acta de auditoría, frena la reposición del fondo, exige reembolso inmediato y reporta a Dirección General.",
                    "C": "Reclasifica esos recibos como gastos de representación por única vez y le hace una advertencia verbal firme.",
                    "D": "Descuenta el monto directamente en la próxima quincena sin levantar acta para evitar un conflicto interno."
                }
            },
            8: {
                "enunciado": "Presidencia pide a las 3:00 p.m. un reporte de rentabilidad y gastos por departamento para una junta imprevista a las 5:30 p.m.:",
                "opciones": {
                    "A": "Extrae la data del sistema, consolida los indicadores clave con análisis de desvíos y entrega el informe a tiempo.",
                    "B": "Exporta los auxiliares contables en Excel tal como salen del sistema para que Presidencia los revise en la junta.",
                    "C": "Solicita mover la junta para mañana a primera hora argumentando que un análisis financiero serio requiere más tiempo.",
                    "D": "Entrega las cifras del mes anterior ajustadas con un estimado porcentual de los gastos conocidos del mes actual."
                }
            },
            9: {
                "enunciado": "Sobre el manejo de errores propios en cálculos, transferencias o reportes financieros:",
                "opciones": {
                    "A": "Jamás en ninguno de mis empleos anteriores he cometido una equivocación en un cálculo, pago o balance.",
                    "B": "Si el error no afecta el saldo final de caja, lo corrijo en el siguiente asiento sin generar alertas innecesarias.",
                    "C": "Al detectar un desfase en mi área, lo asumo con madurez, ejecuto la rectificación y notifico a los involucrados.",
                    "D": "Verifico primero si el desfase se originó por información incompleta de otra área antes de emitir una corrección."
                }
            },
            10: {
                "enunciado": "Un directivo le pide realizar una transferencia urgente a una cuenta personal sin orden de pago ni factura de respaldo:",
                "opciones": {
                    "A": "Ejecuta la transferencia de inmediato por tratarse de un directivo y le pide que envíe el soporte al día siguiente.",
                    "B": "Registra el egreso como un anticipo a proveedores mientras el directivo define a qué partida contable cargarlo.",
                    "C": "Se niega rotundamente y bloquea la operación hasta que la Junta Directiva apruebe el gasto en asamblea.",
                    "D": "Solicita con respeto el soporte administrativo o instrucción formal por escrito requerida para respaldar el egreso."
                }
            },
            11: {
                "enunciado": "El sistema administrativo muestra una diferencia importante entre el inventario teórico y los reportes físicos de almacén:",
                "opciones": {
                    "A": "Ejecuta un ajuste contable de inventario para alinear el sistema con el físico y no frenar la facturación.",
                    "B": "Delega la investigación completamente al Jefe de Almacén y espera su informe final para actualizar libros.",
                    "C": "Coordina una auditoría de conteo físico selectivo con Almacén para conciliar movimientos y corregir la causa raíz.",
                    "D": "Mantiene el inventario teórico en libros hasta el cierre anual, donde se realiza el inventario general certificado."
                }
            },
            12: {
                "enunciado": "Debe implementar en su departamento una reestructuración que implica controles de horario más estrictos y rotación de tareas:",
                "opciones": {
                    "A": "Envía un memorando formal detallando las nuevas reglas y las sanciones aplicables en caso de incumplimiento.",
                    "B": "Reúne al equipo, explica el propósito operativo de los cambios, escucha inquietudes y lidera la transición con seguimiento.",
                    "C": "Aplica los cambios primero con los analistas más nuevos para ir probando el modelo antes de extenderlo a todos.",
                    "D": "Comunica que son directrices estrictas de Presidencia que deben acatarse aunque entiende que generen incomodidad."
                }
            },
            13: {
                "enunciado": "Llega una fiscalización tributaria sorpresiva (SENIAT / Alcaldía) solicitando libros de compras, ventas y retenciones al día:",
                "opciones": {
                    "A": "Verifica la integridad de los libros y soportes, atiende la inspección con solvencia técnica y notifica a Presidencia.",
                    "B": "Pide a los fiscales esperar mientras llama al contador externo para que sea él quien atienda directamente el proceso.",
                    "C": "Entrega las carpetas disponibles en oficina y solicita un plazo formal para consignar los soportes de sucursales.",
                    "D": "Delega la atención inicial en el asistente contable mientras usted revisa si falta algún cierre Z por imprimir."
                }
            },
            14: {
                "enunciado": "En su relación profesional con directores y lineamientos corporativos en empleos previos:",
                "opciones": {
                    "A": "He tenido diferencias técnicas con directores, pero siempre sustenté mi criterio con números y acaté la decisión final.",
                    "B": "Cuando una directriz financiera no me parece viable, prefiero dejar constancia escrita y ejecutarla sin debatir.",
                    "C": "A veces cuesta alinear criterios porque la dirección comercial prioriza ventas sin medir el impacto en flujo de caja.",
                    "D": "En todos mis cargos anteriores trabajé con presidentes y directores absolutamente perfectos y sin errores."
                }
            },
            15: {
                "enunciado": "Detecta que el mensajero interno tardó tres días en depositar cheques de alto valor recibidos de clientes:",
                "opciones": {
                    "A": "Le hace un llamado de atención verbal y le recuerda que los cheques deben depositarse el mismo día sin falta.",
                    "B": "Suspende temporalmente el uso del mensajero para valores y comienza a hacer los depósitos usted misma.",
                    "C": "Indaga la causa, audita los recibos de custodia, aplica el correctivo formal y rediseña el control diario de depósitos.",
                    "D": "Propone a Gerencia eliminar la recepción de cheques para evitar riesgos operativos en el traslado bancario."
                }
            },
            16: {
                "enunciado": "Una analista clave de su equipo atraviesa problemas personales que están reduciendo notablemente su rendimiento en cierres:",
                "opciones": {
                    "A": "Asume parte de sus tareas temporalmente para proteger la calidad de los cierres sin incomodarla con reclamos.",
                    "B": "Le otorga una semana de permiso no remunerado para que resuelva su situación personal y regrese enfocada.",
                    "C": "Le entrega una amonestación escrita formal dejando claro que los asuntos personales no deben afectar el trabajo.",
                    "D": "Sostiene una conversación privada, acuerda metas realistas de regularización y ofrece apoyo dentro de las normas."
                }
            },
            17: {
                "enunciado": "Al revisar la programación semanal de pagos a proveedores, detecta dos facturas con sobreprecio no acordado en la orden de compra:",
                "opciones": {
                    "A": "Retiene el pago de esas dos facturas, notifica a Compras para gestionar nota de crédito y ejecuta el resto de pagos.",
                    "B": "Paga únicamente el monto de la orden de compra original descontando la diferencia sin esperar nota de crédito.",
                    "C": "Detiene toda la programación semanal de pagos hasta que Compras audite el 100% de las facturas del proveedor.",
                    "D": "Cancela la factura completa para no afectar el despacho y solicita al proveedor compensar el monto en el próximo pedido."
                }
            },
            18: {
                "enunciado": "La empresa migrará a un nuevo software ERP y el personal administrativo antiguo muestra fuerte resistencia al cambio:",
                "opciones": {
                    "A": "Mantiene el sistema anterior en paralelo durante seis meses para que el personal se sienta seguro durante el proceso.",
                    "B": "Domina primero la nueva plataforma, lidera con el ejemplo y ejecuta un plan de inducción práctico y progresivo.",
                    "C": "Fija una fecha límite obligatoria de uso del ERP advirtiendo que no se aceptarán reportes hechos en el formato viejo.",
                    "D": "Delega la capacitación completamente en el proveedor del software para que ellos resuelvan las dudas del equipo."
                }
            },
            19: {
                "enunciado": "Respecto a la confidencialidad de nóminas, sueldos gerenciales y estados financieros:",
                "opciones": {
                    "A": "Comparto los rangos salariales con los supervisores de área para que manejen mejor las expectativas de su equipo.",
                    "B": "Jamás en mi vida he sentido la mínima curiosidad ni he emitido un solo comentario sobre asuntos ajenos.",
                    "C": "Resguardo los datos sensibles bajo estricta confidencialidad, control de claves y acceso restringido por rol.",
                    "D": "Guardo los archivos de nómina en mi equipo personal con respaldo en la nube para poder consultarlos en emergencias."
                }
            },
            20: {
                "enunciado": "Un cliente antiguo de alto volumen acumula 60 días de mora, pero Ventas insiste en despacharle un pedido nuevo hoy:",
                "opciones": {
                    "A": "Aprueba un despacho reducido al 50% para mantener activa la relación comercial mientras el cliente se pone al día.",
                    "B": "Pide al cliente un cheque posfechado como garantía para liberar el pedido nuevo sin frenar la facturación.",
                    "C": "Mantiene el bloqueo en sistema, entrega estado de cuenta conciliado y coordina con Ventas un plan de pago previo.",
                    "D": "Traslada el expediente directamente al departamento legal para iniciar acciones de cobro judicial de inmediato."
                }
            },
            21: {
                "enunciado": "Antes de dispersar la nómina quincenal, nota que se calculó por error un bono a un trabajador que estuvo de reposo no remunerado:",
                "opciones": {
                    "A": "Deja pasar el bono en esta quincena para no retrasar el pago general y lo descuenta en la próxima nómina.",
                    "B": "Reprocesa toda la nómina desde cero aunque eso implique pagarle a todo el personal un día después de la fecha.",
                    "C": "Corrige el monto en silencio sin avisar al trabajador, ya que legalmente no le correspondía ese beneficio.",
                    "D": "Corrige el cálculo antes de la transferencia, informa con tacto al trabajador y documenta el ajuste en el expediente."
                }
            },
            22: {
                "enunciado": "La empresa enfrenta una caída temporal de liquidez por retrasos en la cobranza regional y no alcanza para cubrir todo el día:",
                "opciones": {
                    "A": "Elabora un plan de contingencia jerarquizando pagos críticos (nómina, operación) y presenta escenarios a Presidencia.",
                    "B": "Congela todos los pagos a proveedores por 15 días hasta que el flujo de caja recupere su nivel mínimo de seguridad.",
                    "C": "Paga las facturas por orden estricto de vencimiento más antiguo hasta agotar el saldo disponible en las cuentas.",
                    "D": "Solicita una línea de crédito bancaria rápida de corto plazo para cubrir los compromisos sin retrasar a nadie."
                }
            },
            23: {
                "enunciado": "Presidencia le pide coordinar la compra de mobiliario y equipos de oficina para abrir una nueva sucursal en tres semanas:",
                "opciones": {
                    "A": "Cotiza con al menos tres proveedores calificados, evalúa costo-beneficio y tiempos, y ejecuta bajo presupuesto.",
                    "B": "Compra todo con el proveedor habitual de la sede principal para garantizar rapidez y evitar trámites de registro.",
                    "C": "Asigna un presupuesto fijo al coordinador de la nueva sucursal para que compre localmente lo que necesite.",
                    "D": "Prioriza comprar primero los equipos de cómputo y deja el mobiliario para después de la inauguración."
                }
            },
            24: {
                "enunciado": "Sobre su control emocional cuando un colaborador comete una negligencia que afecta un cierre financiero:",
                "opciones": {
                    "A": "Le llamo la atención de inmediato en el área de trabajo para que el resto del equipo tome nota de la gravedad.",
                    "B": "Siento molestia legítima ante descuidos graves, pero canalizo la corrección en privado, con firmeza y respeto.",
                    "C": "Poseo una serenidad absoluta; jamás ninguna persona ni error laboral ha logrado incomodarme o disgustarme.",
                    "D": "Prefiero resolver el error yo misma en silencio y evaluar luego si el colaborador debe continuar en el cargo."
                }
            },
            25: {
                "enunciado": "Un cliente exige reembolso inmediato por un pedido errado, pero Almacén aún no confirma el reingreso físico de la mercancía:",
                "opciones": {
                    "A": "Procesa el reembolso si el vendedor le envía una foto de la mercancía ya montada en el camión de retorno.",
                    "B": "Emite una nota de crédito provisional para descontar en la próxima compra en lugar de devolver dinero en efectivo.",
                    "C": "Le indica al cliente que debe esperar 15 días hábiles estándar mientras se completa el ciclo contable de devoluciones.",
                    "D": "Explica con cortesía la política de notas de crédito y espera la conformidad de ingreso físico de Almacén."
                }
            },
            26: {
                "enunciado": "En un arqueo sorpresivo, la custodia de caja chica presenta un faltante de $30 en efectivo sin comprobante:",
                "opciones": {
                    "A": "Le da 24 horas para ubicar el recibo faltante o reponer el dinero antes de asentar el arqueo en los libros.",
                    "B": "Levanta el acta formal de arqueo, solicita justificación documentada y aplica reposición o descuento según normativa.",
                    "C": "Asienta el faltante como diferencia menor de caja dado que el monto es bajo y la empleada tiene buen historial.",
                    "D": "Suspende inmediatamente a la custodia de sus funciones mientras Auditoría revisa los últimos tres meses."
                }
            },
            27: {
                "enunciado": "A las 6:00 p.m. (hora de salida) termina la compensación bancaria y falta validar créditos para liberar despachos de las 5:00 a.m.:",
                "opciones": {
                    "A": "Deja la validación para las 7:30 a.m. del día siguiente, ya que los camiones pueden salir una hora más tarde.",
                    "B": "Asume la extensión horaria, finaliza la conciliación de créditos reales y deja las órdenes liberadas para despacho.",
                    "C": "Libera únicamente los pedidos de clientes que enviaron comprobante legible y deja el resto para mañana.",
                    "D": "Delega la validación final en la analista de cobranzas para que ella cierre el lote y avise a despacho."
                }
            },
            28: {
                "enunciado": "Debe presentar el informe mensual de gestión administrativa ante la Junta Directiva:",
                "opciones": {
                    "A": "Consolida indicadores de cobranza, gastos, rentabilidad y cumplimiento fiscal junto a recomendaciones accionables.",
                    "B": "Presenta los estados financieros básicos y el saldo de bancos, dejando el análisis operativo a cada gerencia.",
                    "C": "Envía las tablas detalladas de movimientos del mes para que los directores revisen las cuentas que les interesen.",
                    "D": "Destaca principalmente los ahorros logrados en el mes y resume las desviaciones en un anexo secundario."
                }
            },
            29: {
                "enunciado": "En su relación con otras gerencias cuando compiten por presupuesto o reconocimiento interno:",
                "opciones": {
                    "A": "Jamás en mi trayectoria he sentido un solo ápice de desacuerdo, recelo o inconformidad ante decisiones directivas.",
                    "B": "He defendido con firmeza el presupuesto y prioridades de mi área, buscando siempre el consenso institucional.",
                    "C": "Considero que el área comercial suele sobredimensionar sus gastos, por lo que prefiero aplicar recortes preventivos.",
                    "D": "Me enfoco en cumplir estrictamente mi presupuesto asignado sin involucrarme en las prioridades de otras áreas."
                }
            },
            30: {
                "enunciado": "Presidencia le encomienda una auditoría confidencial sobre presuntas irregularidades en un área sensible de la empresa:",
                "opciones": {
                    "A": "Avisa al jefe del área auditada que hará una revisión rutinaria para facilitar el acceso rápido a las carpetas.",
                    "B": "Solicita el apoyo de su equipo administrativo para dividir el trabajo y entregar los resultados en menos tiempo.",
                    "C": "Ejecuta la auditoría con estricto sigilo profesional, recopila evidencias verificables y reporta solo a Presidencia.",
                    "D": "Sugiere a Presidencia contratar una firma externa para evitar conflictos internos con sus pares de trabajo."
                }
            }
        }
    },

    # =========================================================================
    # 03. ALMACENISTA (CJS-ALM) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "03_ALMACENISTA": {
        "codigo": "CJS-ALM",
        "titulo": "EVALUACIÓN PSICOTÉCNICA SITUACIONAL EN ALMACÉN E INVENTARIO",
        "instrucciones": "Lea atentamente cada situación laboral. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de actuar en depósito; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "Al descargar una gandola de flota primaria, nota que tres bultos vienen rotos por mala estiba, pero el chofer está apurado por retornar:",
                "opciones": {
                    "A": "Descarga todo completo para liberar al chofer y luego separa los tres bultos dañados para avisar al jefe.",
                    "B": "Firma la guía con una nota manuscrita al margen y guarda los bultos en el área general mientras los revisan.",
                    "C": "Detiene la descarga de toda la gandola hasta que el proveedor autorice por teléfono el reemplazo de los bultos.",
                    "D": "Separa la mercancía dañada, notifica de inmediato al supervisor y levanta la nota de avería antes de firmar la guía."
                }
            },
            2: {
                "enunciado": "El jefe de almacén le indica barrer y despejar el pasillo principal antes de cargar un pedido urgente que ya espera en el andén:",
                "opciones": {
                    "A": "Carga primero el pedido urgente para no retrasar al camión y limpia el pasillo inmediatamente después.",
                    "B": "Acata la instrucción, despeja y limpia el pasillo con rapidez para trabajar seguro y luego procede con la carga.",
                    "C": "Aparta solo los obstáculos grandes con el pie para poder pasar la transpaleta y deja el barrido para el final.",
                    "D": "Pide a un compañero nuevo que limpie el pasillo mientras usted adelanta el armado del pedido urgente."
                }
            },
            3: {
                "enunciado": "Ingresa un lote nuevo con vencimiento a 12 meses, mientras en el anaquel queda stock del mismo producto que vence en 3 meses:",
                "opciones": {
                    "A": "Ubica el lote nuevo detrás o debajo del antiguo aplicando rotación FIFO/PEPS para despachar primero lo más próximo.",
                    "B": "Coloca el lote nuevo al frente en un lado del anaquel y deja el antiguo al lado para que los despachadores elijan.",
                    "C": "Apila el lote nuevo encima del antiguo por falta de espacio y coloca un papel indicando que primero salgan los de abajo.",
                    "D": "Deja el lote nuevo en el pasillo temporalmente hasta que se termine de despachar el lote de 3 meses."
                }
            },
            4: {
                "enunciado": "En su rutina diaria de esfuerzo físico y trabajo en cuadrilla dentro del almacén:",
                "opciones": {
                    "A": "Cuando un compañero trabaja más lento que el resto, prefiero hacer su parte para sacar la carga más rápido.",
                    "B": "A veces siento cansancio por la carga física pesada, pero mantengo el ritmo constante y el cuidado del producto.",
                    "C": "Jamás en toda mi vida he sentido fatiga, pereza ni desánimo al realizar esfuerzo físico pesado.",
                    "D": "Prefiero que me asignen tareas individuales para avanzar a mi propio ritmo sin depender de otros."
                }
            },
            5: {
                "enunciado": "En el conteo físico diario el sistema indica 150 cajas de un producto, pero usted cuenta físicamente 148 cajas:",
                "opciones": {
                    "A": "Anota 148 en su hoja y espera al conteo de mañana por si las dos cajas aparecen en otro pasillo.",
                    "B": "Verifica si salieron dos cajas como muestras o cambios y, si no las halla, ajusta el reporte para no atrasar el cierre.",
                    "C": "Pregunta al turno anterior si recuerda algún despacho extra antes de avisar al supervisor del faltante.",
                    "D": "Realiza un reconteo detallado, revisa averías y despachos del día, y reporta el faltante exacto al jefe de almacén."
                }
            },
            6: {
                "enunciado": "Un chofer conocido le ofrece invitarle el almuerzo para que agilice su carga sin revisar caja por caja el pedido:",
                "opciones": {
                    "A": "Acepta el gesto por compañerismo y hace una revisión rápida por paleta completa para sacarlo antes.",
                    "B": "Rechaza el almuerzo y deja su camión de último en la cola como medida disciplinaria por intentar apurarlo.",
                    "C": "Agradece con respeto, rechaza el ofrecimiento y realiza el chequeo completo bulto por bulto según factura.",
                    "D": "Le permite que él mismo monte las cajas mientras usted verifica únicamente el conteo total al cerrar la compuerta."
                }
            },
            7: {
                "enunciado": "Al maniobrar una paleta con la transpaleta, golpea accidentalmente un estante y abolla dos cajas de mercancía:",
                "opciones": {
                    "A": "Revisa que los envases internos no estén rotos y, si parecen intactos, despacha las cajas en un pedido grande.",
                    "B": "Notifica de inmediato al jefe de almacén para inspeccionar el contenido y registrar formalmente la novedad.",
                    "C": "Aparta las dos cajas en la zona de averías sin avisar para no interrumpir al supervisor en hora pico.",
                    "D": "Reempaca los productos buenos en otra caja vacía y descarta el cartón abollado para evitar pérdidas."
                }
            },
            8: {
                "enunciado": "Son las 4:45 p.m. (sale a las 5:00 p.m.) y llega un camión imprevisto con mercancía crítica que requiere descarga inmediata:",
                "opciones": {
                    "A": "Apoya con disposición al equipo en la descarga organizada, extendiendo su jornada según la necesidad operativa.",
                    "B": "Ayuda durante los 15 minutos que le quedan de turno y a las 5:00 p.m. entrega la posta al compañero de guardia.",
                    "C": "Avisa al supervisor que solo puede quedarse si le confirman por escrito el pago de horas extras antes de empezar.",
                    "D": "Descarga lo más rápido posible sin clasificar por lote para terminar cerca de las 5:00 p.m. y ordenar mañana."
                }
            },
            9: {
                "enunciado": "Sobre el uso de equipos de protección personal (botas de seguridad, faja, guantes) durante la faena:",
                "opciones": {
                    "A": "Cumplo el 100% de las normas cada segundo; jamás me he quitado un guante o faja ni por calor extremo.",
                    "B": "Uso las botas siempre, pero los guantes y la faja solo cuando voy a levantar bultos mayores a 20 kilos.",
                    "C": "Procuro usar siempre el equipo completo asignado, aunque en momentos de mucho calor resulte incómodo.",
                    "D": "Mantengo el equipo a la mano en el pasillo para ponérmelo cada vez que inicia la descarga de una gandola."
                }
            },
            10: {
                "enunciado": "Un cliente frecuente que retira en almacén le pide añadir dos bultos extra que no están en factura, prometiendo facturarlos en oficina ahora mismo:",
                "opciones": {
                    "A": "Se los monta en el vehículo para agilizar y acompaña al cliente hasta administración para verificar que los facture.",
                    "B": "Le aparta los dos bultos en el andén, pero no los monta hasta que regrese con la factura adicional emitida.",
                    "C": "Se los entrega confiando en que es cliente antiguo y anota el pendiente en su libreta para avisar a facturación.",
                    "D": "Le explica con firmeza y educación que solo despacha lo facturado y lo orienta a tramitar primero el adicional en oficina."
                }
            },
            11: {
                "enunciado": "Debe armar un pedido complejo con 20 renglones donde varias presentaciones tienen empaques casi idénticos:",
                "opciones": {
                    "A": "Agrupa primero las cajas por color y tamaño para avanzar rápido y revisa códigos solo en las referencias parecidas.",
                    "B": "Pide al chofer que le vaya leyendo la lista en voz alta mientras usted toma las cajas del pasillo.",
                    "C": "Verifica código por código, descripción y fecha de cada bulto contra el picking list antes de montarlo.",
                    "D": "Arma el pedido de memoria en los productos que ya conoce bien y verifica etiqueta únicamente en los nuevos."
                }
            },
            12: {
                "enunciado": "Su supervisor le llama la atención porque apiló cajas por encima de la altura segura con riesgo de caída:",
                "opciones": {
                    "A": "Le explica que lo hizo por falta de espacio en el pasillo y que las cajas de arriba son livianas y no se caerán.",
                    "B": "Acepta la corrección, reestiba la paleta asegurando el amarre y respeta la altura máxima reglamentaria.",
                    "C": "Baja únicamente la última fila de cajas para cumplir la altura sin rearmar el resto de la estiba.",
                    "D": "Reestiba la paleta en el momento, aunque comenta luego con el equipo que el espacio del depósito es insuficiente."
                }
            },
            13: {
                "enunciado": "Durante una lluvia fuerte detecta una filtración de agua en el techo cayendo cerca de un lote de harina y azúcar:",
                "opciones": {
                    "A": "Traslada de inmediato la mercancía a zona seca, cubre los bultos expuestos con plástico y reporta la filtración.",
                    "B": "Coloca un tobo debajo de la gotera y avisa a mantenimiento para que repare el techo cuando escampe.",
                    "C": "Llama primero al jefe de almacén para pedir autorización antes de mover el lote de su ubicación asignada.",
                    "D": "Mueve únicamente los bultos que ya se están mojando y deja el resto de la paleta en su sitio."
                }
            },
            14: {
                "enunciado": "En su relación con jefes y supervisores de almacén en trabajos anteriores:",
                "opciones": {
                    "A": "He tenido desacuerdos sobre cómo organizar una carga, pero siempre los resolví conversando con respeto.",
                    "B": "Cuando una orden operativa no me parece práctica, la ejecuto pero dejo claro que tomará más tiempo.",
                    "C": "Prefiero que me indiquen la meta del día y me dejen organizar el orden de carga a mi criterio.",
                    "D": "En todos mis trabajos anteriores tuve jefes absolutamente perfectos con los que jamás tuve la menor diferencia."
                }
            },
            15: {
                "enunciado": "Llega un camión de reparto con una devolución de mercancía de varios clientes al final de la tarde:",
                "opciones": {
                    "A": "Cuenta únicamente el total de bultos cerrados para firmar rápido al chofer y revisa fechas al día siguiente.",
                    "B": "Recibe lo que se ve en buen estado y deja las cajas abiertas aparte para que el supervisor decida qué hacer.",
                    "C": "Revisa bulto por bulto, valida sellos, fechas de caducidad y causal de rechazo, y firma con el estado real.",
                    "D": "Firma la nota de devolución con la observación 'por revisar' para no retrasar el cierre del camión."
                }
            },
            16: {
                "enunciado": "Administración le pide apoyo urgente para mover unas cajas pesadas de archivos hacia un depósito secundario:",
                "opciones": {
                    "A": "Les indica que debe terminar primero sus despachos pendientes y que si sobra tiempo al final del día los apoya.",
                    "B": "Les explica con amabilidad que su jefe debe autorizar por escrito cualquier tarea fuera del área de almacén.",
                    "C": "Deja pausado un pedido en curso para ayudarlos de inmediato y quedar bien con el área administrativa.",
                    "D": "Coordina el momento oportuno con su supervisor y presta el apoyo con buena disposición sin descuidar despachos."
                }
            },
            17: {
                "enunciado": "Al organizar un anaquel encuentra varios bultos que vencen la próxima semana y no han rotado:",
                "opciones": {
                    "A": "Los aparta, elabora un reporte de riesgo de vencimiento y notifica al jefe para gestionar salida comercial.",
                    "B": "Los coloca al frente de la estiba para que salgan en los próximos pedidos de la semana sin alarmar a nadie.",
                    "C": "Los deja en su sitio anotando la fecha en su libreta para avisar si no se venden antes del viernes.",
                    "D": "Pregunta a los despachadores si algún cliente suele comprar ese producto para incluirlo en la carga de mañana."
                }
            },
            18: {
                "enunciado": "La empresa instala cámaras de seguridad nuevas en todos los pasillos del almacén para auditar el inventario:",
                "opciones": {
                    "A": "Trabaja igual que siempre, aunque considera que genera un ambiente tenso sentirse observado todo el turno.",
                    "B": "Entiende la medida como un respaldo tanto para el resguardo de la mercancía como para la transparencia del equipo.",
                    "C": "Evita hacer pausas o revisar el celular en los pasillos y se limita a cumplir estrictamente lo que le ordenan.",
                    "D": "Consulta con sus compañeros si la empresa les informó formalmente el alcance de las grabaciones."
                }
            },
            19: {
                "enunciado": "Si durante la jornada se le resbala y rompe un empaque o comete un error en un conteo:",
                "opciones": {
                    "A": "Si el daño es solo en el cartón exterior, lo refuerzo con cinta transparente para no generar una merma innecesaria.",
                    "B": "Jamás en mi vida laboral se me ha caído o roto un producto de las manos ni me he equivocado contando.",
                    "C": "Cuando se me ha dañado algo o he contado mal, lo reporto de inmediato para corregirlo con transparencia.",
                    "D": "Separo el producto dañado en el área de averías y lo reporto al final de la semana junto al consolidado."
                }
            },
            20: {
                "enunciado": "Al armar un pedido, observa discretamente que un compañero guarda un producto pequeño de la empresa en su morral:",
                "opciones": {
                    "A": "Habla en privado con el compañero al salir del turno para pedirle que lo devuelva y evitarle un problema mayor.",
                    "B": "Se enfoca en su trabajo sin involucrarse para no generar conflictos internos en la cuadrilla.",
                    "C": "Notifica con discreción e inmediatez al jefe de almacén o seguridad para frenar el hurto y resguardar su integridad.",
                    "D": "Le advierte en voz alta que hay cámaras en el pasillo para que devuelva el producto en ese instante."
                }
            },
            21: {
                "enunciado": "Llega un cargamento grande que requiere descargar toda la gandola antes del mediodía con el equipo completo:",
                "opciones": {
                    "A": "Trabaja a máxima velocidad la primera hora para adelantar y luego reduce el ritmo para recuperar energías.",
                    "B": "Se encarga de contar y anotar en la planilla para coordinar a los compañeros más jóvenes que hacen la fuerza.",
                    "C": "Propone al supervisor dividir la descarga en dos turnos para evitar fatiga excesiva en la cuadrilla.",
                    "D": "Trabaja hombro a hombro manteniendo sincronía en la cadena, ritmo parejo y postura ergonómica segura."
                }
            },
            22: {
                "enunciado": "Al terminar la jornada, el pasillo donde trabajó quedó con restos de cartón, plástico elástico y paletas vacías:",
                "opciones": {
                    "A": "Apila las paletas vacías a un lado y deja los restos de plástico para el personal de limpieza del turno siguiente.",
                    "B": "Recoge, despeja y ordena su área de trabajo antes de salir, dejando el pasillo limpio y seguro para mañana.",
                    "C": "Recoge solo los cartones grandes que estorban el paso y deja el barrido fino para la mañana siguiente.",
                    "D": "Avisa al jefe de almacén que terminó la carga y pregunta si el equipo de mantenimiento pasará a limpiar."
                }
            },
            23: {
                "enunciado": "El supervisor le pide hacer un conteo selectivo urgente de rubros de alto valor justo al iniciar su hora de almuerzo:",
                "opciones": {
                    "A": "Coordina con el supervisor tomar su almuerzo inmediatamente después y ejecuta el conteo físico con exactitud.",
                    "B": "Le propone hacer el conteo apenas regrese de almorzar para no trabajar con hambre ni perder concentración.",
                    "C": "Hace un conteo visual rápido de las paletas completas para salir en 10 minutos y no perder su hora de comida.",
                    "D": "Pide a otro compañero que aún no va a almorzar que le cubra el conteo mientras usted come."
                }
            },
            24: {
                "enunciado": "Sobre el manejo de tensiones o discusiones con choferes y compañeros en el andén:",
                "opciones": {
                    "A": "Si alguien me habla golpeado en el andén, le respondo con el mismo tono firme para hacerme respetar.",
                    "B": "En ocasiones he sentido impaciencia ante retrasos ajenos, pero mantengo el control y resuelvo dialogando.",
                    "C": "Tengo una paciencia infinita; absolutamente nada ni nadie ha logrado hacerme molestar jamás.",
                    "D": "Cuando surge una discusión, dejo el área y le pido al supervisor que resuelva con esa persona."
                }
            },
            25: {
                "enunciado": "Al cargar un camión foráneo nota que faltan 5 cajas para completar una factura y no hay más stock en almacén:",
                "opciones": {
                    "A": "Completa las 5 cajas con una presentación muy similar del mismo precio y avisa al chofer para que explique al cliente.",
                    "B": "Despacha el camión incompleto anotando el faltante en la copia del chofer para que luego emitan nota de crédito.",
                    "C": "Notifica de inmediato a Facturación y Despacho para corregir la guía y factura antes de que salga la unidad.",
                    "D": "Retiene el camión en el andén hasta que Compras confirme si llega reposición esa misma tarde."
                }
            },
            26: {
                "enunciado": "La transpaleta manual que está usando presenta una rueda trabada que dificulta el rodamiento:",
                "opciones": {
                    "A": "Continúa usándola solo para cargas livianas durante el día para no detener el despacho y avisa al cierre.",
                    "B": "La deja estacionada en la esquina y toma otra transpaleta disponible sin perder tiempo llenando reportes.",
                    "C": "Intenta destrabar la rueda golpeándola con una herramienta para no esperar al personal de mantenimiento.",
                    "D": "Reporta la falla al jefe para su revisión y reparación, la señaliza y utiliza una herramienta en buen estado."
                }
            },
            27: {
                "enunciado": "Debe ubicar mercancía pesada en los niveles superiores de un estante metálico industrial:",
                "opciones": {
                    "A": "La sube con cuidado sin zunchar la paleta completa porque los bultos pesan lo suficiente para no moverse.",
                    "B": "Usa el equipo adecuado, respeta el límite de carga por nivel y asegura la paleta según normas de apilamiento.",
                    "C": "Deja la mercancía pesada en el piso del pasillo temporalmente para evitar riesgos al subirla tan alto.",
                    "D": "Desarma la paleta y sube las cajas a mano con ayuda de una escalera para distribuir mejor el peso."
                }
            },
            28: {
                "enunciado": "Un transportista externo le ofrece comprarle en efectivo 3 paletas de madera viejas que están apartadas en el patio:",
                "opciones": {
                    "A": "Rechaza el ofrecimiento indicando que los activos de la empresa no se venden y reporta el incidente al jefe.",
                    "B": "Le responde que no tiene autorización para venderlas y le sugiere hablar directamente con la administración.",
                    "C": "Le entrega las paletas dañadas sin cobrarle nada para despejar espacio en el patio de maniobras.",
                    "D": "Consulta con un compañero antiguo si la empresa suele permitir que los choferes se lleven las paletas rotas."
                }
            },
            29: {
                "enunciado": "Respecto al compañerismo y cuando otro almacenista recibe un reconocimiento o ascenso:",
                "opciones": {
                    "A": "Nunca en mi vida he sentido la mínima envidia, comparación ni incomodidad por los logros de otros.",
                    "B": "A veces siento sana competencia, pero me enfoco en cumplir mis tareas con excelencia para ganarme mi espacio.",
                    "C": "Considero que a veces influye más la cercanía con los supervisores que el esfuerzo físico diario.",
                    "D": "Me concentro únicamente en hacer mi trabajo y cumplir mi horario sin comparar mi desempeño con nadie."
                }
            },
            30: {
                "enunciado": "Se detecta un faltante grave de inventario y la Gerencia convoca a toda la cuadrilla para auditar el área:",
                "opciones": {
                    "A": "Se limita a responder solo por los pasillos que usted atendió sin opinar sobre el trabajo del resto.",
                    "B": "Señala de inmediato las fallas de control que ha visto en otros turnos para deslindar su responsabilidad.",
                    "C": "Colabora con total transparencia en la auditoría, facilita sus registros y coopera en el esclarecimiento.",
                    "D": "Propone esperar a fin de mes para ver si el faltante se corrige con las devoluciones pendientes de ruta."
                }
            }
        }
    },

    # =========================================================================
    # 04. ANALISTA DE COBRANZA (CJS-COB) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "04_ANALISTA_DE_COBRANZA": {
        "codigo": "CJS-COB",
        "titulo": "EVALUACIÓN PSICOTÉCNICA SITUACIONAL EN COBRANZAS Y CONCILIACIÓN BANCARIA",
        "instrucciones": "Lea con atención cada situación laboral y de relacionamiento con clientes y vendedores. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de actuar; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "A primera hora recibe los estados de cuenta y observa varias transferencias sin número de factura ni nombre claro del depositante:",
                "opciones": {
                    "A": "Las deja en una cuenta de depósitos por identificar y espera a que los clientes o vendedores envíen el soporte.",
                    "B": "Las aplica provisionalmente a los clientes que tienen facturas por montos exactos similares para liberar despachos.",
                    "C": "Envía el listado completo al grupo de ventas preguntando de quién es cada depósito antes de empezar a conciliar.",
                    "D": "Identifica montos, bancos y horas, cruza con los reportes de ruta y concilia los depósitos confirmados antes de despacho."
                }
            },
            2: {
                "enunciado": "Un vendedor insiste en desbloquear a un cliente clave con 35 días de mora, asegurando que pagará en efectivo al recibir el nuevo pedido:",
                "opciones": {
                    "A": "Desbloquea el código por única vez si el vendedor le envía el compromiso por escrito en el grupo corporativo.",
                    "B": "Mantiene el bloqueo según política de crédito, explica el procedimiento y solicita soporte de pago previo a liberar.",
                    "C": "Autoriza un despacho parcial por el 30% del pedido para que el cliente pueda vender y cancelar la deuda vieja.",
                    "D": "Transfiere la decisión al facturador para que consulte directamente con el Gerente de Ventas."
                }
            },
            3: {
                "enunciado": "Un cliente envía un comprobante de transferencia por $500 para liberar un pedido, pero la tipografía de la imagen luce editada:",
                "opciones": {
                    "A": "Verifica el estado de cuenta bancario real, confirma ausencia de fondos, frena el despacho y notifica a Gerencia y Asesor.",
                    "B": "Le pide al cliente que reenvíe el comprobante en formato PDF directo del banco sin alertar aún a la Gerencia.",
                    "C": "Espera 2 horas por si se trata de una transferencia interbancaria lenta antes de reportar la sospecha.",
                    "D": "Bloquea de inmediato al cliente de forma permanente y le escribe advirtiéndole que el comprobante es fraudulento."
                }
            },
            4: {
                "enunciado": "Respecto a su desempeño y control emocional gestionando cobros a clientes morosos difíciles:",
                "opciones": {
                    "A": "Cuando un cliente se vuelve evasivo, prefiero delegar la cobranza presencial al vendedor de la ruta.",
                    "B": "He sentido desgaste mental ante deudores difíciles, pero mantengo la firmeza profesional y el autocontrol.",
                    "C": "Jamás en toda mi vida laboral he sentido molestia, tensión ni impaciencia al gestionar un cobro difícil.",
                    "D": "Procuro ser flexible con los plazos cuando el cliente muestra buena disposición para evitar perder la cuenta."
                }
            },
            5: {
                "enunciado": "Un cliente moroso se niega a pagar una factura completa alegando que hace dos meses tuvo mermas que nadie le reconoció:",
                "opciones": {
                    "A": "Le exige cancelar el 100% de la factura vencida primero, indicándole que las mermas se reclaman por otra vía.",
                    "B": "Le descuenta temporalmente el monto de las mermas para cobrar la diferencia hoy y regularizar la nota después.",
                    "C": "Pausa la gestión de cobro de esa factura hasta que Ventas y Almacén resuelvan el reclamo histórico.",
                    "D": "Valida con Almacén y Ventas si existe devolución formal y concilia un abono inmediato sobre el saldo no disputado."
                }
            },
            6: {
                "enunciado": "Al final de la tarde un vendedor le entrega tres cheques de clientes foráneos para remitir a la Gerencia Administrativa:",
                "opciones": {
                    "A": "Los guarda en un sobre sellado en su gaveta con llave para revisarlos y entregarlos a primera hora mañana.",
                    "B": "Verifica únicamente que los montos coincidan con las facturas y los entrega al mensajero para llevarlos a Gerencia.",
                    "C": "Revisa montos, firmas, fechas y endosos, llena el formato de control y los entrega formalmente ese mismo día.",
                    "D": "Recibe los cheques, emite un recibo simple al vendedor y los entrega a Gerencia en el corte semanal."
                }
            },
            7: {
                "enunciado": "Al auditar una ruta foránea detecta que el 40% de los clientes supera los 30 días de mora permitidos:",
                "opciones": {
                    "A": "Emite informe consolidado de morosidad, aplica bloqueos preventivos y coordina con Supervisión un operativo de cobro.",
                    "B": "Llama directamente a los clientes morosos antes de informar a Gerencia para dar oportunidad de recuperar la ruta.",
                    "C": "Envía el listado al supervisor de ventas para que él decida a qué clientes conviene bloquear esta semana.",
                    "D": "Bloquea únicamente a los clientes con montos mayores a $500 para no paralizar completamente las ventas de la zona."
                }
            },
            8: {
                "enunciado": "Son las 5:45 p.m. (sale a las 6:00 p.m.) y Ventas envía 15 comprobantes urgentes para liberar pedidos que viajan de madrugada:",
                "opciones": {
                    "A": "Valida los 15 depósitos en banco en línea, libera los que tienen fondos confirmados y cierra el reporte para despacho.",
                    "B": "Valida los que alcance hasta las 6:00 p.m. y deja los restantes para las 7:30 a.m. del día siguiente.",
                    "C": "Libera los pedidos de clientes con buen historial basándose en las capturas y concilia en banco a primera hora.",
                    "D": "Notifica a Ventas que los comprobantes enviados después de las 5:30 p.m. pasan automáticamente al despacho siguiente."
                }
            },
            9: {
                "enunciado": "Respecto a la rigurosidad numérica y el cuadre de comprobantes de pago:",
                "opciones": {
                    "A": "Jamás en ninguno de mis empleos anteriores he tenido una diferencia de un solo centavo al conciliar una cuenta.",
                    "B": "Cuando las diferencias son menores a un dólar por redondeo, las ajusto automáticamente para agilizar el cierre.",
                    "C": "Al detectar un descuadre en una cuenta por cobrar, reviso comprobante por comprobante hasta corregirlo con transparencia.",
                    "D": "Si el saldo no cuadra tras dos revisiones, escalo el caso a Contabilidad para que rastreen el origen en el sistema."
                }
            },
            10: {
                "enunciado": "Un cliente paga en divisas en efectivo en oficina, pero está apurado y pide retirar mercancía sin esperar el recibo oficial:",
                "opciones": {
                    "A": "Recibe el efectivo, le firma una nota simple en la copia de la factura y emite el recibo oficial cuando él se retire.",
                    "B": "Le pide que entregue el dinero directamente en caja principal para que ellos decidan si lo atienden sin recibo.",
                    "C": "Le sugiere realizar una transferencia bancaria desde su teléfono para evitar manejar efectivo sin comprobante.",
                    "D": "Explica con cortesía que todo ingreso exige recibo numerado y sellado, lo procesa ágilmente y entrega su copia."
                }
            },
            11: {
                "enunciado": "Varios vendedores se quejan porque toman pedidos de clientes bloqueados al no recibir la lista actualizada a tiempo:",
                "opciones": {
                    "A": "Les recuerda que ellos mismos pueden consultar el estatus de deuda de cada cliente en su aplicación antes de vender.",
                    "B": "Envía la lista de bloqueados cada lunes por la mañana para que la fuerza comercial planifique su semana.",
                    "C": "Establece un corte diario a primera hora, actualiza estatus en sistema y difunde el listado oficial antes de iniciar ruta.",
                    "D": "Propone suspender temporalmente los bloqueos automáticos en el sistema hasta mejorar la comunicación interna."
                }
            },
            12: {
                "enunciado": "Un cliente con factura vencida de alto monto ofrece un cheque diferido a 20 días para que le despachen un pedido nuevo hoy:",
                "opciones": {
                    "A": "Recibe el cheque diferido como garantía y libera un pedido nuevo por un monto equivalente al 50%.",
                    "B": "Aplica la política de crédito, eleva el caso a Gerencia Administrativa y no libera despacho sin fondos o aval formal.",
                    "C": "Rechaza el cheque de plano y le informa que solo se le venderá de contado estricto durante los próximos tres meses.",
                    "D": "Acepta el cheque diferido si el cliente firma un pagaré adicional respaldando el pago en la fecha acordada."
                }
            },
            13: {
                "enunciado": "En la conciliación de fin de mes detecta que un depósito de $300 fue acreditado por error dos veces al mismo cliente:",
                "opciones": {
                    "A": "Reversa el registro duplicado, corrige el estado de cuenta real del cliente y documenta el ajuste en el informe mensual.",
                    "B": "Deja el saldo como está este mes y realiza una nota de débito el mes siguiente para no alterar el cierre actual.",
                    "C": "Notifica primero al vendedor para que le avise al cliente antes de reversar el saldo en el sistema.",
                    "D": "Aplica los $300 sobrantes a otra factura pendiente del mismo grupo comercial para cuadrar el banco rápido."
                }
            },
            14: {
                "enunciado": "En su relación con gerencias administrativas y metas de recuperación de cartera:",
                "opciones": {
                    "A": "He debatido metas de morosidad con gerentes usando análisis de cartera, pero siempre acaté la directriz final.",
                    "B": "Cuando una meta de cobranza parece poco realista por el mercado, prefiero enfocarme en los clientes más recuperables.",
                    "C": "Me desempeño mejor cuando me fijan el objetivo mensual y me dejan organizar libremente mi método de llamadas.",
                    "D": "En todas las empresas donde laboré tuve gerentes de cobranza absolutamente perfectos y libres de fallas."
                }
            },
            15: {
                "enunciado": "Un asesor de ventas le pide prestados $100 en efectivo de los cobros del día para gasolina de ruta, prometiendo reponerlos mañana:",
                "opciones": {
                    "A": "Se los facilita únicamente si firma un vale de caja chica con autorización telefónica de su supervisor.",
                    "B": "Le presta dinero de su bolsillo personal para ayudarlo con la ruta sin tocar los fondos de la empresa.",
                    "C": "Niega la solicitud explicando que los fondos de cobranza son intocables y lo orienta a tramitar viáticos regulares.",
                    "D": "Consulta con Gerencia Administrativa si puede emitir un adelanto provisional tomando el efectivo de cobranza."
                }
            },
            16: {
                "enunciado": "Al revisar la antigüedad de saldos encuentra una deuda de 90 días sin ninguna gestión de cobro registrada en el expediente:",
                "opciones": {
                    "A": "Envía el expediente directamente a Cobranza Legal por haber superado el límite máximo de 90 días de mora.",
                    "B": "Solicita al vendedor actual de la zona que visite al cliente y averigüe por qué nunca se cobró esa factura.",
                    "C": "Incluye la factura en el reporte mensual de cuentas de difícil recuperación para que Contabilidad la provisione.",
                    "D": "Reconstruye soportes, contacta al cliente formalmente, exige pago y coordina plan de liquidación o pase a legal."
                }
            },
            17: {
                "enunciado": "Por una falla de enlace, el sistema no está descontando automáticamente las notas de crédito de devoluciones emitidas por Almacén:",
                "opciones": {
                    "A": "Cruza manualmente las notas de crédito autorizadas contra las facturas, concilia saldos reales y abre ticket a Sistemas.",
                    "B": "Suspende las llamadas de cobro a los clientes con devoluciones hasta que Sistemas restablezca el enlace automático.",
                    "C": "Cobra el monto bruto de las facturas explicando a los clientes que la nota de crédito se aplicará en la compra siguiente.",
                    "D": "Pide a Contabilidad que cargue manualmente las notas de crédito al cierre de mes para evitar duplicidades."
                }
            },
            18: {
                "enunciado": "Un cliente moroso llega muy alterado a la oficina reclamando en voz alta que le bloquearon el crédito injustamente:",
                "opciones": {
                    "A": "Le pide con firmeza que baje el tono de voz o no podrá atenderlo y llama al supervisor de ventas.",
                    "B": "Mantiene la calma, lo invita a un área privada, le muestra el estado de cuenta detallado y busca un acuerdo de pago.",
                    "C": "Le ofrece desbloquearle el código por 24 horas para calmar la situación mientras revisan juntos las facturas.",
                    "D": "Solicita a su gerente que atienda directamente al cliente para evitar que la discusión escale en el pasillo."
                }
            },
            19: {
                "enunciado": "Respecto a la confidencialidad de saldos deudores y solvencia financiera de los clientes:",
                "opciones": {
                    "A": "Comento el estatus de morosidad de un cliente con otros vendedores de la zona para que estén prevenidos.",
                    "B": "Jamás en toda mi vida he sentido la mínima curiosidad por saber cuánto dinero manejan los clientes.",
                    "C": "Manejo la información financiera y saldos de clientes con estricta reserva y ética profesional.",
                    "D": "Comparto el listado general de morosos en el grupo de despacho para que los choferes sepan a quién cobrar."
                }
            },
            20: {
                "enunciado": "Un supervisor de ventas le pide omitir del reporte semanal que dos de sus rutas van al 50% de cobro porque están cerrando pagos hoy:",
                "opciones": {
                    "A": "Incluye los pagos en proceso como cobrados en el gráfico semanal con una nota pequeña indicando que están por confirmar.",
                    "B": "Pospone el envío del reporte dos horas para dar oportunidad al supervisor de subir su indicador antes de la reunión.",
                    "C": "Presenta los indicadores reales liquidados con transparencia y anexa el desglose objetivo de los clientes atrasados.",
                    "D": "Reporta el 50% real y solicita una reunión aparte con Gerencia para advertir que el supervisor intentó alterar datos."
                }
            },
            21: {
                "enunciado": "Un cliente mayorista transfiere el pago de una factura grande, pero faltan $5 por deducción de comisión interbancaria:",
                "opciones": {
                    "A": "Mantiene bloqueado el despacho hasta que el cliente transfiera los $5 exactos para no generar diferencias en libros.",
                    "B": "Aplica la factura como pagada al 100% y carga los $5 a gastos bancarios de la empresa sin avisar al cliente.",
                    "C": "Avisa al vendedor para que cobre los $5 en efectivo en su próxima visita y libera el pedido de inmediato.",
                    "D": "Contacta al cliente, aclara la comisión bancaria, concilia el ajuste contable según política y libera el despacho."
                }
            },
            22: {
                "enunciado": "Gerencia Administrativa le pide el informe semanal de recuperación de cartera y proyección de ingresos para flujo de caja:",
                "opciones": {
                    "A": "Envía únicamente el total cobrado en banco durante la semana y el saldo total pendiente por cobrar.",
                    "B": "Consolida cobros liquidados, segmenta la mora por tramos y proyecta ingresos según compromisos confirmados.",
                    "C": "Proyecta la semana siguiente repitiendo el porcentaje promedio de recuperación de los últimos dos meses.",
                    "D": "Pide a cada asesor que estime cuánto cobrará en la semana y suma esas cifras como proyección oficial."
                }
            },
            23: {
                "enunciado": "Al recibir cheques de un asesor de ventas, nota que uno presenta una pequeña tachadura en el monto en letras:",
                "opciones": {
                    "A": "Lo deposita igual esperando que el banco lo apruebe dado que el monto en números está claro y legible.",
                    "B": "Le pide al asesor que el cliente firme al lado de la tachadura para validar la corrección antes de depositarlo.",
                    "C": "Rechaza el instrumento no conforme, asienta la novedad en minuta y solicita al asesor gestionar su reemplazo.",
                    "D": "Recibe el cheque en custodia provisional y libera el pedido mientras el cliente emite uno nuevo."
                }
            },
            24: {
                "enunciado": "Sobre el manejo de la frustración cuando un mes no se alcanza la meta de recuperación de cartera:",
                "opciones": {
                    "A": "Enfoco el análisis principalmente en el bajo seguimiento de cobranza que hicieron los vendedores en campo.",
                    "B": "He tenido cierres estancados, pero analizo causas raíz, reoriento la estrategia de contacto y persisto con disciplina.",
                    "C": "Poseo una serenidad inalterable; ningún obstáculo económico ni meta incumplida me ha preocupado jamás.",
                    "D": "Acepto que en meses de baja liquidez del mercado el resultado depende más de los clientes que de la gestión."
                }
            },
            25: {
                "enunciado": "Un cliente solicita aumentar su límite de crédito por encima del manual para hacer una compra grande de temporada:",
                "opciones": {
                    "A": "Le aprueba un aumento temporal por 15 días si tiene buen historial de pagos en los últimos seis meses.",
                    "B": "Le niega la solicitud de inmediato explicando que los límites del manual no admiten excepciones.",
                    "C": "Le sugiere dividir la compra en dos pedidos de contado y crédito para no superar su límite actual.",
                    "D": "Solicita recaudos financieros actualizados, revisa historial y remite expediente con recomendación a Gerencia."
                }
            },
            26: {
                "enunciado": "En el cuadre diario detecta que un cliente pagó por transferencia pero reportó un número de referencia equivocado:",
                "opciones": {
                    "A": "Rechaza el reporte de pago y pide al vendedor que vuelva a solicitar el comprobante correcto al cliente.",
                    "B": "Coteja el extracto bancario por fecha, hora, cuenta origen y monto exacto, y aplica el pago corrigiendo la referencia.",
                    "C": "Deja el pago pendiente sin aplicar hasta que el cliente llame a reclamar por su estado de cuenta.",
                    "D": "Aplica el pago con la referencia errada tal como vino para no retrasar el despacho y anota corregirlo después."
                }
            },
            27: {
                "enunciado": "A las 6:00 p.m. concluye la compensación nocturna y hay que validar los últimos créditos para liberar camiones de las 5:00 a.m.:",
                "opciones": {
                    "A": "Deja la validación para las 7:00 a.m. del día siguiente informando a Logística que retrase una hora la salida.",
                    "B": "Asume la extensión horaria, verifica los últimos créditos en banco, concilia pedidos prioritarios y libera órdenes.",
                    "C": "Libera los pedidos de las rutas más lejanas basándose en los reportes de ventas y concilia en la mañana.",
                    "D": "Solicita a la administradora que revise ella los créditos finales desde su teléfono para cerrar el lote."
                }
            },
            28: {
                "enunciado": "Detecta que un asesor retuvo durante 48 horas efectivo cobrado a un cliente antes de entregarlo a la empresa:",
                "opciones": {
                    "A": "Levanta el reporte formal con fechas de recibo vs. ingreso real y lo eleva a Gerencia Administrativa y Supervisión.",
                    "B": "Recibe el dinero completo y le advierte en privado al asesor que si vuelve a ocurrir lo reportará a Gerencia.",
                    "C": "Aplica el pago con la fecha actual sin mencionar el retraso, ya que el monto total ingresó completo.",
                    "D": "Llama al cliente para confirmar si realmente entregó el efectivo hace dos días antes de hacer cualquier comentario."
                }
            },
            29: {
                "enunciado": "En su relación con compañeros del área administrativa cuando otros reciben reconocimientos:",
                "opciones": {
                    "A": "Nunca en toda mi vida he sentido la mínima envidia, molestia ni recelo por los incentivos que reciben otros.",
                    "B": "A veces siento sana emulación ante buenos resultados ajenos, enfocándome en mejorar mis índices de recuperación.",
                    "C": "Considero que en la empresa suele reconocerse más al área de ventas que al trabajo silencioso de cobranzas.",
                    "D": "Me concentro exclusivamente en mis indicadores sin prestar atención a los reconocimientos de otros departamentos."
                }
            },
            30: {
                "enunciado": "Presidencia le encomienda auditar en reserva la cartera incobrable histórica para depuración legal:",
                "opciones": {
                    "A": "Consulta con los supervisores de ventas qué clientes antiguos siguen operando antes de iniciar la revisión.",
                    "B": "Delega la búsqueda de facturas físicas viejas en el archivista y usted consolida únicamente el resumen en Excel.",
                    "C": "Ejecuta la auditoría con sigilo, clasifica la cartera por causal, audita soportes físicos y reporta a Presidencia.",
                    "D": "Propone dar de baja automáticamente todas las cuentas con más de un año de vencimiento para agilizar el cierre."
                }
            }
        }
    },

    # =========================================================================
    # 05. ANALISTA DE COMPRAS (CJS-COM) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "05_ANALISTA_DE_COMPRAS": {
        "codigo": "CJS-COM",
        "titulo": "EVALUACIÓN PSICOTÉCNICA SITUACIONAL EN COMPRAS Y ABASTECIMIENTO",
        "instrucciones": "Lea con atención cada situación laboral y de negociación con proveedores. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de actuar; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "Un proveedor habitual le envía una sugerencia de pedido mensual, pero al cruzar con inventario físico y rotación nota un 40% extra en productos lentos:",
                "opciones": {
                    "A": "Aprueba la orden con un recorte general del 20% para mantener buen volumen y no afectar la relación comercial.",
                    "B": "Rechaza la sugerencia completa y solicita al proveedor que envíe una nueva propuesta basada solo en productos líderes.",
                    "C": "Acepta el pedido completo pidiendo al proveedor un plazo de crédito adicional para compensar la baja rotación.",
                    "D": "Ajusta las cantidades según historial de venta y stock mínimo, sustenta con datos y emite la orden corregida."
                }
            },
            2: {
                "enunciado": "Al ingresar una factura de un proveedor clave nota un aumento de precio del 8% que no fue notificado ni autorizado previamente:",
                "opciones": {
                    "A": "Ingresa la factura para no frenar la descarga y avisa a Ventas para que suba el precio al público de inmediato.",
                    "B": "Retiene el ingreso contable, exige al proveedor nota de crédito o lista oficial y notifica a Gerencia Administrativa.",
                    "C": "Recibe la mercancía y carga la factura con el precio anterior en sistema mientras el proveedor aclara la diferencia.",
                    "D": "Devuelve el camión completo al proveedor sin descargar hasta que envíe la factura refacturada con el precio viejo."
                }
            },
            3: {
                "enunciado": "Almacén reporta que 20 cajas de un producto de alta rotación llegaron con empaques rotos y fecha de vencimiento menor a 60 días:",
                "opciones": {
                    "A": "Tramita de inmediato la nota de devolución/avería, retiene el pago equivalente y exige reposición de producto apto.",
                    "B": "Negocia un descuento rápido del 15% con el proveedor para recibir el lote y pasarlo a oferta comercial esta semana.",
                    "C": "Recibe las 20 cajas para no quedar sin stock y solicita al proveedor que compense la merma en el próximo pedido.",
                    "D": "Autoriza recibir solo las cajas con empaque sano aunque venzan en 60 días, rechazando únicamente las rotas."
                }
            },
            4: {
                "enunciado": "Respecto a su desempeño bajo presión ante quiebres de inventario o alzas imprevistas de precios:",
                "opciones": {
                    "A": "Cuando un proveedor retrasa una cotización, prefiero emitir la orden con el último precio conocido para no perder tiempo.",
                    "B": "He sentido tensión ante quiebres o alzas imprevistas, pero mantengo la calma y evalúo alternativas de suministro.",
                    "C": "Jamás en mi trayectoria laboral he sentido preocupación, cansancio ni frustración ante un retraso logístico.",
                    "D": "Prefiero concentrarme en los proveedores principales y delegar el seguimiento de rubros menores a los asistentes."
                }
            },
            5: {
                "enunciado": "A primera hora debe entregar el reporte diario de cuentas por pagar a Gerencia, pero faltan 3 facturas por conciliar retenciones:",
                "opciones": {
                    "A": "Entrega el reporte puntual omitiendo esas 3 facturas y las suma en el corte del día siguiente ya conciliadas.",
                    "B": "Retrasa el envío del reporte dos horas hasta tener las 3 retenciones cuadradas para no enviar datos incompletos.",
                    "C": "Incluye las 3 facturas con un cálculo estimado de retención para cumplir la hora y luego solicita ajuste contable.",
                    "D": "Concilia de inmediato los comprobantes de retención, actualiza el estado de cuenta y entrega el informe consolidado."
                }
            },
            6: {
                "enunciado": "El representante de un proveedor nuevo le ofrece un obsequio personal costoso para que priorice sus productos en la próxima compra:",
                "opciones": {
                    "A": "Acepta el obsequio por cortesía comercial dejando claro que igual evaluará su propuesta bajo criterios objetivos.",
                    "B": "Lo recibe y lo rifa entre el personal de oficina para que no se interprete como un beneficio personal.",
                    "C": "Rechaza el ofrecimiento con firmeza defendiendo la política de compras éticas y reporta el hecho a Presidencia.",
                    "D": "Agradece el gesto, lo devuelve discretamente sin escalarlo a Presidencia para no dañar la relación comercial."
                }
            },
            7: {
                "enunciado": "En el inventario semanal conjunto con Almacén detectan un faltante injustificado de 15 bultos de un producto importado de alto valor:",
                "opciones": {
                    "A": "Solicita a Almacén que realice un segundo conteo al cierre del día antes de emitir cualquier alerta formal.",
                    "B": "Levanta reporte formal de discrepancia, audita facturas de ingreso contra despachos y notifica a Almacén y Administración.",
                    "C": "Verifica primero con el proveedor si despachó 15 bultos de menos en la última gandola antes de avisar a Gerencia.",
                    "D": "Asienta una reserva preventiva en el próximo pedido para evitar quiebre mientras Almacén aclara la diferencia."
                }
            },
            8: {
                "enunciado": "Urge reponer una línea crítica antes del fin de semana, pero el proveedor principal tiene la cuenta bloqueada por una factura vencida:",
                "opciones": {
                    "A": "Concilia con Administración el soporte de pago, lo envía al proveedor para liberar la cuenta y gestiona despacho prioritario.",
                    "B": "Busca de inmediato un distribuidor secundario aunque el costo sea 10% mayor para no depender del desbloqueo.",
                    "C": "Notifica a Administración el bloqueo y espera a que Tesorería le confirme cuándo se efectuará el pago.",
                    "D": "Solicita al proveedor un despacho parcial de contado mientras Administración regulariza la factura vencida."
                }
            },
            9: {
                "enunciado": "Sobre la exactitud al cargar especificaciones técnicas (códigos, marcas, gramajes) en el sistema administrativo:",
                "opciones": {
                    "A": "Jamás en ninguno de mis empleos anteriores he cometido una sola equivocación al cargar un código o gramaje.",
                    "B": "Si la descripción queda ligeramente distinta pero el precio es correcto, la ajusto en el siguiente mantenimiento.",
                    "C": "Cuando he cometido una imprecisión en una ficha técnica, la rectifico de inmediato y notifico a las áreas afectadas.",
                    "D": "Confío en la carga automática desde la factura del proveedor y solo reviso manualmente los productos nuevos."
                }
            },
            10: {
                "enunciado": "Un proveedor exige con insistencia el comprobante de retención de IVA e ISLR de una factura pagada la semana pasada, pero Tributos no lo ha emitido:",
                "opciones": {
                    "A": "Le indica al proveedor que el área de Tributos tiene sus propios plazos y le da el correo de esa oficina.",
                    "B": "Envía al proveedor el cálculo preliminar en Excel como respaldo mientras Tributos emite el comprobante oficial.",
                    "C": "Le pide esperar hasta el cierre de quincena, fecha habitual en la que se envían todos los comprobantes juntos.",
                    "D": "Gestiona con prioridad ante Tributos la emisión del soporte oficial y lo remite al proveedor disculpando la demora."
                }
            },
            11: {
                "enunciado": "Al ingresar un cargamento de detergente, la factura dice 'Presentación 500 g', pero lo descargado físicamente en almacén es de '400 g':",
                "opciones": {
                    "A": "Registra la factura tal como viene impresa por motivos fiscales y pide a Almacén rotular el lote como 400 g.",
                    "B": "Recibe la mercancía como 400 g en inventario y deja la factura pendiente en espera de una nota de ajuste.",
                    "C": "Frena el ingreso en sistema, levanta no conformidad física vs. factura, gestiona rectificación y carga lo real.",
                    "D": "Acepta el lote de 400 g si el proveedor compensa la diferencia de gramaje enviando unidades extra sin costo."
                }
            },
            12: {
                "enunciado": "Debe presentar el reporte mensual de compras consolidando volúmenes, variaciones de precios y notas de crédito pendientes:",
                "opciones": {
                    "A": "Envía el listado completo de órdenes emitidas en el mes con el monto total invertido por proveedor.",
                    "B": "Consolida la data del sistema, analiza variaciones de costos y presenta el balance detallado de notas de crédito.",
                    "C": "Presenta solo los aumentos de precio de los 10 productos líderes para mantener el informe breve y ejecutivo.",
                    "D": "Entrega el reporte de compras ejecutadas y deja las notas de crédito pendientes para el informe de Administración."
                }
            },
            13: {
                "enunciado": "Dos proveedores ofrecen el mismo producto: uno da 3% de descuento comercial con entrega en 5 días y otro entrega en 24 horas sin descuento:",
                "opciones": {
                    "A": "Evalúa el nivel de stock: si hay riesgo de quiebre prioriza las 24 horas; si hay cobertura, aprovecha el 3% con Ventas.",
                    "B": "Elige siempre el 3% de descuento porque la función principal de Compras es proteger el margen financiero.",
                    "C": "Divide el pedido 50% y 50% entre ambos proveedores para asegurar abastecimiento rápido y algo de ahorro.",
                    "D": "Prioriza al proveedor de 24 horas para garantizar disponibilidad inmediata y evitar reclamos de la fuerza comercial."
                }
            },
            14: {
                "enunciado": "En su relación con las políticas de compras y directrices establecidas por Presidencia:",
                "opciones": {
                    "A": "He tenido puntos de vista distintos sobre márgenes con directores, pero presenté comparativas y respeté la directriz.",
                    "B": "Cuando una compra urgente requiere agilidad, prefiero ejecutarla y luego formalizar las cotizaciones comparativas.",
                    "C": "A veces las aprobaciones de Presidencia retrasan buenas oportunidades de precio, por lo que intento cerrar primero.",
                    "D": "En todas las empresas donde laboré tuve directores absolutamente infalibles con los que jamás tuve discrepancias."
                }
            },
            15: {
                "enunciado": "Almacén le entrega formatos acumulados de dos semanas por devoluciones de productos no aptos y retorno de cartón:",
                "opciones": {
                    "A": "Procesa únicamente las devoluciones de producto de alto valor y deja el cartón para el cierre mensual.",
                    "B": "Devuelve los formatos a Almacén exigiendo que en adelante los entreguen semanalmente para poder gestionarlos.",
                    "C": "Procesa formalmente los reclamos ante proveedores, coordina recolección física y gestiona las notas de crédito.",
                    "D": "Archiva los formatos y descuenta el monto directamente en el próximo pago al proveedor sin esperar recolección."
                }
            },
            16: {
                "enunciado": "Un proveedor estratégico le avisa que en 72 horas aplicará un aumento general del 15% en toda su cartera:",
                "opciones": {
                    "A": "Emite de inmediato una orden de compra grande antes del aumento para asegurar margen y luego informa a Presidencia.",
                    "B": "Reenvía el correo del proveedor a Gerencia Comercial y Administración para que ellos decidan si conviene comprar.",
                    "C": "Compra solo los 2 productos de mayor rotación usando el presupuesto habitual sin alterar el flujo de caja.",
                    "D": "Evalúa capacidad financiera y de almacenaje, proyecta demanda y gestiona compra anticipada con aval de Presidencia."
                }
            },
            17: {
                "enunciado": "Al cotejar facturas contra órdenes de compra aprobadas, nota que un proveedor incluyó un cargo por flete que no fue pactado:",
                "opciones": {
                    "A": "Reclama el cobro con base en la orden aprobada, solicita nota de crédito y autoriza pago solo por lo pactado.",
                    "B": "Paga el flete esta vez si el monto es menor al 2% de la factura para no retrasar el abastecimiento de la semana.",
                    "C": "Consulta con Logística si el flete está dentro del precio de mercado antes de decidir si lo reclama al proveedor.",
                    "D": "Descuenta el flete unilateralmente al momento de pagar sin solicitar nota de crédito formal al proveedor."
                }
            },
            18: {
                "enunciado": "Coinciden tres gandolas de flota primaria el mismo día en la sede central y el andén solo admite una a la vez:",
                "opciones": {
                    "A": "Informa a Almacén las placas de las tres gandolas para que ellos las descarguen estrictamente por orden de llegada.",
                    "B": "Coordina previamente con Almacén un cronograma escalonado por andén, priorizando los rubros de mayor demanda.",
                    "C": "Pide a uno de los proveedores reprogramar su entrega para el día siguiente para evitar congestión en el patio.",
                    "D": "Prioriza la descarga de la gandola que viene de más lejos sin consultar qué producto urge más a Ventas."
                }
            },
            19: {
                "enunciado": "Sobre la confidencialidad de listas de costos, convenios de pago y márgenes de proveedores:",
                "opciones": {
                    "A": "Menciono los precios de un proveedor ante su competidor de forma general para lograr mejores descuentos.",
                    "B": "Jamás en toda mi vida he sentido la mínima curiosidad ni he mirado información comercial ajena.",
                    "C": "Custodio costos, convenios y márgenes con estricta reserva profesional y ética en cada negociación.",
                    "D": "Comparto los costos de compra con los supervisores de ventas para que entiendan por qué no se pueden bajar precios."
                }
            },
            20: {
                "enunciado": "Al revisar el inventario en sistema nota que un producto de alta rotación está a solo dos días de llegar a stock cero:",
                "opciones": {
                    "A": "Incluye el producto con mayor volumen en la orden semanal regular que sale dentro de tres días.",
                    "B": "Avisa a Ventas que racionen los pedidos de ese producto mientras llega la reposición habitual.",
                    "C": "Activa orden de reposición prioritaria, coordina despacho express con el proveedor y notifica a Ventas.",
                    "D": "Verifica primero con Almacén si hay existencias en devoluciones o en otra sucursal antes de emitir orden nueva."
                }
            },
            21: {
                "enunciado": "Al actualizar una lista de precios por aumento de proveedor, el sistema se pone lento y no permite guardar los cambios:",
                "opciones": {
                    "A": "Pide a Ventas pausar la facturación de esa marca hasta el día siguiente mientras Sistemas revisa el servidor.",
                    "B": "Envía la nueva lista en Excel al grupo de vendedores para que coticen con ella mientras se actualiza el sistema.",
                    "C": "Reintenta cargar los precios cada hora sin abrir ticket a Sistemas asumiendo que es congestión temporal.",
                    "D": "Reporta la falla prioritaria a Sistemas, mantiene control manual documentado y actualiza apenas normalice."
                }
            },
            22: {
                "enunciado": "Llega un lote donde el empaque secundario (cartón exterior) viene golpeado, pero el producto interno está intacto:",
                "opciones": {
                    "A": "Recibe la mercancía normalmente ya que el producto interno está en buen estado y no afecta el consumo.",
                    "B": "Recibe dejando constancia firmada en la nota de recepción, solicita material de reempaque y notifica a Almacén.",
                    "C": "Rechaza el lote completo exigiendo que el proveedor reempaque todo en su planta antes de volver a enviarlo.",
                    "D": "Acepta el lote pidiendo a Almacén que lo despache prioritariamente a mayoristas que no exigen cajas impecables."
                }
            },
            23: {
                "enunciado": "Debe planificar la reposición de una línea de consumo masivo previo a temporada alta (navidad o regreso a clases):",
                "opciones": {
                    "A": "Analiza histórico de temporadas previas, valida tiempos de entrega y planifica compra escalonada sin saturar almacén.",
                    "B": "Emite una sola compra masiva con un mes de antelación para asegurar inventario y evitar aumentos de precio.",
                    "C": "Aumenta un 30% el pedido habitual del mes anterior y va ajustando semanalmente según cómo arranque la venta.",
                    "D": "Solicita a Gerencia de Ventas la proyección exacta por SKU y compra estrictamente lo que ellos indiquen."
                }
            },
            24: {
                "enunciado": "Respecto al control emocional cuando un proveedor incumple repetidamente las fechas de entrega pactadas:",
                "opciones": {
                    "A": "Expreso mi molestia con tono enérgico en la llamada para que el proveedor entienda la urgencia real del caso.",
                    "B": "Siento molestia legítima ante incumplimientos, pero canalizo el reclamo con firmeza institucional y apego al acuerdo.",
                    "C": "Poseo una serenidad perfecta; jamás nada ni nadie en el trabajo me ha causado incomodidad o enfado.",
                    "D": "Evito confrontar al proveedor por teléfono y simplemente empiezo a reducirle las órdenes de compra en silencio."
                }
            },
            25: {
                "enunciado": "El Jefe de Almacén le informa que en una descarga llegaron 5 bultos de más respecto a la factura del proveedor:",
                "opciones": {
                    "A": "Guarda los 5 bultos en cuarentena esperando a ver si el proveedor los reclama durante el mes.",
                    "B": "Los ingresa al inventario para compensar mermas anteriores que ese mismo proveedor nunca reconoció.",
                    "C": "Pide al chofer que se los lleve de vuelta sin firmar ningún documento adicional para no alterar la factura.",
                    "D": "Notifica formalmente al proveedor sobre el sobrante físico para su debida facturación o retiro documentado."
                }
            },
            26: {
                "enunciado": "Gerencia Administrativa le pide un informe de cuentas por pagar a proveedores con vencimiento mayor a 30 días:",
                "opciones": {
                    "A": "Exporta el listado crudo de facturas vencidas del sistema y lo remite a Administración para que priorice pagos.",
                    "B": "Emite el reporte por antigüedad, concilia notas de crédito pendientes y sugiere prioridades según criticidad de stock.",
                    "C": "Incluye solo las facturas de proveedores activos estratégicos y deja los menores en un anexo aparte.",
                    "D": "Contacta primero a los proveedores para pedir prórroga antes de entregar el listado de vencimientos a Gerencia."
                }
            },
            27: {
                "enunciado": "Al emitir una orden de compra, el proveedor avisa que descontinuó el producto principal y ofrece un sustituto de mayor precio y otro gramaje:",
                "opciones": {
                    "A": "Emite una orden pequeña de prueba con el sustituto para no quedar sin stock mientras Ventas evalúa aceptación.",
                    "B": "Evalúa ficha técnica, costeo y margen, consulta viabilidad con Gerencia Comercial y solicita aval antes de ordenar.",
                    "C": "Pausa la compra de esa categoría hasta la reunión mensual de negocio para decidir si se busca otro proveedor.",
                    "D": "Rechaza el sustituto por ser más costoso y busca un producto más económico en otro proveedor sin consultar a Ventas."
                }
            },
            28: {
                "enunciado": "Un lote comprado anteriormente quedó con fecha de caducidad a 90 días y baja rotación en el almacén:",
                "opciones": {
                    "A": "Coordina con Ventas y Administración una estrategia comercial (oferta/combo/pronto pago) para acelerar la rotación.",
                    "B": "Notifica por correo a Gerencia de Ventas la existencia del lote para que ellos diseñen el plan de salida.",
                    "C": "Solicita al proveedor un canje del lote por producto más fresco aunque la política comercial no lo contemple.",
                    "D": "Detiene nuevas compras de esa marca y espera a que el inventario actual se venda con la demanda regular."
                }
            },
            29: {
                "enunciado": "Respecto a los reconocimientos o ascensos otorgados a otros analistas del área administrativa:",
                "opciones": {
                    "A": "Nunca en toda mi vida he sentido la mínima envidia, recelo ni inconformidad por los logros de mis compañeros.",
                    "B": "A veces siento sana aspiración ante los logros ajenos, enfocándome en perfeccionar mis negociaciones y costos.",
                    "C": "Considero que el área de Compras suele ser menos visible que Ventas al momento de otorgar bonos o ascensos.",
                    "D": "Me concentro estrictamente en mis indicadores de abastecimiento sin comparar mi avance con el de otros."
                }
            },
            30: {
                "enunciado": "Presidencia le encomienda liderar la negociación de un acuerdo anual de exclusividad y volumen con una marca líder:",
                "opciones": {
                    "A": "Negocia primero el mejor descuento posible por volumen y luego presenta el contrato a Presidencia para firma.",
                    "B": "Solicita al proveedor su propuesta estándar de exclusividad y la traslada a Presidencia con sus observaciones.",
                    "C": "Cruza histórico de rotación, analiza capacidad de almacenaje y flujo de pago, negocia condiciones y presenta a Presidencia.",
                    "D": "Propone firmar primero un acuerdo trimestral piloto para no comprometer a la empresa en metas anuales altas."
                }
            }
        }
    },

    # =========================================================================
    # 06. ANALISTA DE CONCILIACIÓN (CJS-CNC) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "06_ANALISTA_DE_CONCILIACION": {
        "codigo": "CJS-CNC",
        "titulo": "EVALUACIÓN PSICOTÉCNICA SITUACIONAL EN CONCILIACIÓN BANCARIA Y AUDITORÍA",
        "instrucciones": "Lea con detenimiento cada situación contable y bancaria. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de actuar; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "En el estado de cuenta principal detecta un débito bancario por $450 bajo concepto 'Comisión Especial' sin soporte ni aviso previo:",
                "opciones": {
                    "A": "Lo contabiliza como gasto bancario del mes para no retrasar el cierre y luego pregunta al ejecutivo de cuenta.",
                    "B": "Lo deja como partida en tránsito sin asentar en libros esperando que el banco lo reverse el próximo mes.",
                    "C": "Consulta primero con Tesorería si autorizaron algún servicio especial antes de iniciar un reclamo bancario.",
                    "D": "Levanta reclamo formal con el ejecutivo bancario, asienta la partida como débito no reconocido y notifica a Gerencia."
                }
            },
            2: {
                "enunciado": "Al conciliar un traspaso de $5.000 entre dos empresas del mismo grupo, la emisora registra la salida pero la receptora no tiene el crédito:",
                "opciones": {
                    "A": "Registra el ingreso en tránsito en la receptora para cuadrar el grupo y verifica el banco al final de la semana.",
                    "B": "Solicita el váucher original, valida estatus en cámara de compensación y coordina con Tesorería antes de asentar.",
                    "C": "Pide a Contabilidad reversar temporalmente la salida en la empresa emisora hasta que aparezcan los fondos.",
                    "D": "Aguarda 72 horas hábiles estándar por tratarse de una transferencia interbancaria antes de pedir soportes."
                }
            },
            3: {
                "enunciado": "Al cotejar soportes físicos contra ingresos cargados por Cobranzas, detecta que un váucher de depósito fue ingresado dos veces:",
                "opciones": {
                    "A": "Anula el asiento duplicado, corrige el saldo real de la cuenta y emite reporte de inconsistencia a Cobranzas y Auditoría.",
                    "B": "Avisa en privado a la analista de cobranzas para que ella misma reverse el registro y evitar escalarlo.",
                    "C": "Realiza un ajuste neto al cierre del mes agrupando todas las diferencias de digitación en un solo asiento.",
                    "D": "Deja una nota en la conciliación bancaria indicando el duplicado y espera autorización de Gerencia para corregir."
                }
            },
            4: {
                "enunciado": "Respecto a su desempeño y rigor analítico conciliando altos volúmenes de transacciones bajo presión:",
                "opciones": {
                    "A": "Cuando una diferencia es muy pequeña, prefiero cerrar primero las cuentas grandes y revisarla después del cierre.",
                    "B": "He sentido cansancio visual ante listados extensos, pero verifico línea por línea hasta hallar la causa exacta.",
                    "C": "Jamás en toda mi vida laboral he cometido un error de digitación ni he dejado de cuadrar al primer intento.",
                    "D": "Prefiero conciliar primero los montos mayores y agrupar las comisiones bancarias menores en un solo cálculo."
                }
            },
            5: {
                "enunciado": "En el cierre mensual, un cheque emitido a un proveedor hace más de 120 días sigue figurando como 'girado y no cobrado':",
                "opciones": {
                    "A": "Lo mantiene como partida en tránsito indefinidamente hasta que el banco notifique formalmente su caducidad.",
                    "B": "Ejecuta el reverso contable automático al cumplir 120 días y notifica luego a Cuentas por Pagar.",
                    "C": "Reclasifica el monto a una cuenta de pasivos antiguos sin contactar al proveedor para no reactivar el cobro.",
                    "D": "Valida con Cuentas por Pagar y el proveedor el estatus del cheque, gestiona anulación y ejecuta el reverso formal."
                }
            },
            6: {
                "enunciado": "Al conciliar un pago a un proveedor extranjero, la tasa de cambio aplicada por el banco difiere de la registrada en contabilidad:",
                "opciones": {
                    "A": "Ajusta la tasa en el comprobante contable para que coincida con el banco sin abrir cuenta de diferencial cambiario.",
                    "B": "Deja la diferencia abierta en la conciliación bancaria para que Contabilidad la ajuste al cierre del ejercicio anual.",
                    "C": "Calcula el diferencial cambiario exacto, asienta el ajuste respectivo y soporta con el comprobante bancario.",
                    "D": "Aplica el saldo faltante como gasto bancario internacional para cuadrar el movimiento de forma rápida."
                }
            },
            7: {
                "enunciado": "En la conciliación diaria de nómina detecta dos transferencias devueltas por el banco por cuenta errónea del trabajador:",
                "opciones": {
                    "A": "Notifica de inmediato a Nómina y RRHH con el rechazo, concilia el reintegro y mantiene identificada la partida.",
                    "B": "Registra el reintegro en banco y espera a que los trabajadores reclamen su pago para enviarles el soporte.",
                    "C": "Solicita a Tesorería emitir cheques manuales de inmediato para resolverle a los trabajadores sin pasar por Nómina.",
                    "D": "Mantiene la nómina como pagada al 100% y deja los reintegros en una cuenta puente hasta la próxima quincena."
                }
            },
            8: {
                "enunciado": "Son las 5:40 p.m. (sale a las 6:00 p.m.) y Gerencia pide con urgencia el cierre de conciliaciones bancarias para junta directiva:",
                "opciones": {
                    "A": "Consolida los balances conciliados, detalla partidas en tránsito justificadas y entrega el informe ejecutivo a tiempo.",
                    "B": "Envía las cuentas principales ya cuadradas y aclara que las cuentas secundarias se enviarán mañana a primera hora.",
                    "C": "Entrega el saldo bancario en línea comparado con el saldo del sistema sin detallar aún las partidas en tránsito.",
                    "D": "Pide extender el plazo hasta mañana a las 8:00 a.m. para garantizar una revisión sin apuros ni riesgos de error."
                }
            },
            9: {
                "enunciado": "Sobre la exactitud en el cuadre de libros mayores y estados de cuenta bancarios:",
                "opciones": {
                    "A": "Jamás en ninguno de mis empleos anteriores he tenido una diferencia de un centavo entre libro mayor y banco.",
                    "B": "Si una cuenta no cuadra por pocos centavos tras dos revisiones, la ajusto a redondeo bancario para no atrasarme.",
                    "C": "Ante una discrepancia en cuenta corriente, aplico auditoría cruzada metódica hasta aclarar el origen de la partida.",
                    "D": "Cuando el sistema administrativo arroja desfases repetidos, reporto a Sistemas y pauso esa cuenta hasta que corrijan."
                }
            },
            10: {
                "enunciado": "Al auditar cheques devueltos de clientes, nota que el banco debitó comisiones que aún no se han cargado a los clientes emisores:",
                "opciones": {
                    "A": "Contabiliza las comisiones como gasto financiero operativo de la empresa por ser montos menores.",
                    "B": "Envía un correo general a Ventas recordándoles que los cheques devueltos generan comisiones que deben cobrar.",
                    "C": "Acumula las comisiones en una cuenta transitoria para trasladarlas a los clientes únicamente al cierre trimestral.",
                    "D": "Registra la nota de débito bancaria y remite soporte a Cuentas por Cobrar para cargarla al cliente emisor."
                }
            },
            11: {
                "enunciado": "Por una falla técnica, el software administrativo no permite conciliar automáticamente las operaciones de un banco secundario:",
                "opciones": {
                    "A": "Pausa la conciliación de ese banco mientras Sistemas repara el módulo para evitar duplicar trabajo manual.",
                    "B": "Concilia manualmente solo los movimientos mayores a $1.000 y deja los menores para cuando vuelva el enlace.",
                    "C": "Ejecuta conciliación manual en hoja estructurada, cruza váucher por váucher y reporta la falla a Sistemas.",
                    "D": "Solicita a Gerencia suspender temporalmente el uso de ese banco hasta que el software quede operativo."
                }
            },
            12: {
                "enunciado": "Un directivo le pide no reflejar en la conciliación bancaria un retiro en efectivo relevante hecho desde la cuenta corporativa:",
                "opciones": {
                    "A": "Lo deja temporalmente como partida en tránsito sin detallar el concepto hasta que el directivo entregue soporte.",
                    "B": "Explica con respeto que todo movimiento debe registrarse, lo asienta como pendiente por justificar y reporta a Presidencia.",
                    "C": "Le solicita al directivo que le envíe la instrucción por correo para resguardar su responsabilidad y acata la orden.",
                    "D": "Registra el retiro bajo el rubro general de gastos administrativos para no exponer el nombre del directivo."
                }
            },
            13: {
                "enunciado": "Encuentra un crédito bancario de $1.200 no identificado que no coincide con ninguna factura ni cobranza reportada:",
                "opciones": {
                    "A": "Lo registra en 'Depósitos no identificados', notifica a Cobranzas y Ventas con fecha y referencia, sin aplicarlo a ciegas.",
                    "B": "Busca clientes con saldos cercanos a $1.200 y llama directamente a sus administradores para preguntar si depositaron.",
                    "C": "Espera cinco días hábiles por si el banco reversa un error de abono antes de reportarlo a Cobranzas.",
                    "D": "Lo aplica provisionalmente a la cuenta de ingresos varios para cuadrar el banco y luego reclasifica si reclaman."
                }
            },
            14: {
                "enunciado": "En su relación con jefaturas contables y auditores sobre reclasificación de partidas en empleos previos:",
                "opciones": {
                    "A": "He tenido divergencias técnicas con auditores, resolviéndolas con apego a normas contables y respeto jerárquico.",
                    "B": "Prefiero aplicar exactamente el criterio del auditor externo sin debatir para agilizar la firma de los balances.",
                    "C": "A veces las gerencias piden reclasificar partidas para simplificar reportes, por lo que prefiero mantener mi criterio.",
                    "D": "En todas las empresas donde laboré tuve jefes de finanzas absolutamente perfectos y libres de errores."
                }
            },
            15: {
                "enunciado": "Al revisar pagos a proveedores extranjeros, falta la confirmación bancaria (SWIFT) de una transferencia de alto monto:",
                "opciones": {
                    "A": "Da por conciliada la operación si el monto ya aparece debitado en el estado de cuenta local de la empresa.",
                    "B": "Cierra la conciliación anexando el correo del proveedor donde indica que está esperando los fondos.",
                    "C": "Mantiene la partida en tránsito, solicita el mensaje SWIFT formal al banco y no cierra esa cuenta sin el soporte.",
                    "D": "Pide al proveedor extranjero que confirme por escrito la recepción para sustituir el documento SWIFT."
                }
            },
            16: {
                "enunciado": "A primera hora detecta que una cuenta corriente amaneció con sobregiro bancario no autorizado por cobro de cheques imprevistos:",
                "opciones": {
                    "A": "Espera hasta el mediodía para ver si las cobranzas de la mañana cubren el sobregiro antes de alarmar a Gerencia.",
                    "B": "Solicita al banco una dispensa de intereses por 24 horas antes de notificar el sobregiro a Tesorería.",
                    "C": "Verifica qué cheques causaron el sobregiro y pide a Cuentas por Pagar explicar por qué se emitieron sin fondos.",
                    "D": "Alerta de inmediato a Gerencia y Tesorería, cuantifica intereses asociados y coordina traspaso urgente de fondos."
                }
            },
            17: {
                "enunciado": "Al conciliar gastos bancarios nota que el banco cobra un mantenimiento 20% mayor a la tarifa pactada en el contrato corporativo:",
                "opciones": {
                    "A": "Cuantifica el cobro indebido acumulado, prepara comparativo con el contrato y tramita reclamo de reintegro.",
                    "B": "Asume la nueva tarifa entendiendo que los bancos suelen ajustar sus comisiones periódicamente sin previo aviso.",
                    "C": "Envía un correo informal al ejecutivo bancario preguntando por el aumento sin cuantificar los meses anteriores.",
                    "D": "Incluye la observación en el informe mensual para que Gerencia decida si conviene cambiar de entidad bancaria."
                }
            },
            18: {
                "enunciado": "Se retrasan tres días los váuchers físicos de depósito enviados desde una agencia foránea:",
                "opciones": {
                    "A": "Pausa la conciliación de esa agencia hasta que llegue la valija física para trabajar únicamente con originales.",
                    "B": "Solicita soportes digitales escaneados, ejecuta conciliación preliminar y coteja contra originales al recibirlos.",
                    "C": "Concilia basándose únicamente en los montos del estado bancario y archiva los físicos cuando lleguen.",
                    "D": "Notifica a Gerencia el retraso de la agencia y solicita sanción administrativa por incumplir el cronograma."
                }
            },
            19: {
                "enunciado": "Sobre la confidencialidad de saldos bancarios, firmas autorizadas y movimientos financieros corporativos:",
                "opciones": {
                    "A": "Comparto los saldos generales de liquidez con Compras para que sepan cuándo conviene negociar pagos de contado.",
                    "B": "Jamás en toda mi vida he sentido la mínima curiosidad por mirar el saldo de una cuenta ajena.",
                    "C": "Custodio estados bancarios, transferencias y claves bajo estricta reserva profesional y acceso restringido.",
                    "D": "Guardo copias de respaldo de las conciliaciones en mi correo personal para poder consultarlas fuera de oficina."
                }
            },
            20: {
                "enunciado": "Al auditar la conciliación de una empresa filial detecta una partida conciliatoria de $800 arrastrada por más de 6 meses:",
                "opciones": {
                    "A": "Propone ajustar la diferencia contra resultados acumulados para limpiar el balance sin invertir más horas.",
                    "B": "Mantiene la partida en tránsito anexando una nota aclaratoria de que corresponde a la gestión anterior.",
                    "C": "Reconstruye el historial de hace 6 meses, ubica el váucher o cheque de origen y ejecuta el saneamiento documentado.",
                    "D": "Solicita al analista de la filial que resuelva la partida en 48 horas antes de aceptar el cierre consolidado."
                }
            },
            21: {
                "enunciado": "El sistema contable está muy lento y Gerencia exige el reporte de conciliación de divisas antes de las 12:00 m.:",
                "opciones": {
                    "A": "Notifica a Gerencia que el informe se entregará en la tarde debido a la lentitud del servidor contable.",
                    "B": "Entrega únicamente los saldos finales en bancos de divisas y deja el cruce con libros para cuando el sistema responda.",
                    "C": "Trabaja en el sistema lento hasta las 12:00 m. y entrega lo que haya alcanzado a conciliar hasta esa hora.",
                    "D": "Exporta auxiliares a una hoja estructurada local, realiza el cruce analítico de divisas y entrega el informe puntual."
                }
            },
            22: {
                "enunciado": "Al revisar cheques cobrados nota que uno fue pagado por un monto mayor al emitido en la orden de pago (posible alteración):",
                "opciones": {
                    "A": "Consulta primero con Cuentas por Pagar si hubo un ajuste de última hora que no se anotó en la orden original.",
                    "B": "Solicita de inmediato imagen del cheque al banco, coteja con la orden original y activa denuncia bancaria y legal.",
                    "C": "Registra la diferencia como partida por aclarar mientras el proveedor confirma cuánto dinero recibió realmente.",
                    "D": "Informa verbalmente a la administradora al final del día para no generar alarma innecesaria en la oficina."
                }
            },
            23: {
                "enunciado": "Un traspaso entre cuentas propias figura debitado en la cuenta origen, pero tras 48 horas no aparece acreditado en la destino:",
                "opciones": {
                    "A": "Formaliza reclamo bancario con la referencia del débito, mantiene ambas partidas identificadas y hace seguimiento diario.",
                    "B": "Espera 5 días hábiles completos porque los bancos suelen tardar en compensar traspasos de montos altos.",
                    "C": "Asienta el crédito en la cuenta destino asumiendo que el dinero aparecerá pronto para no descuadrar libros.",
                    "D": "Solicita a Tesorería emitir un segundo traspaso para no afectar la liquidez mientras el banco resuelve el primero."
                }
            },
            24: {
                "enunciado": "Sobre el autocontrol emocional ante descuadres contables complejos que persisten durante horas:",
                "opciones": {
                    "A": "Cuando llevo mucho tiempo sin hallar un descuadre, prefiero pasar a otra cuenta y dejar esa pendiente varios días.",
                    "B": "He sentido cansancio ante diferencias esquivas, pero aplico método, pausas breves y rigor hasta cuadrar el balance.",
                    "C": "Poseo una serenidad inalterable; ningún descuadre numérico ni presión de auditoría me ha incomodado jamás.",
                    "D": "Me presiono trabajando sin parar aunque el cansancio me haga revisar las mismas líneas varias veces."
                }
            },
            25: {
                "enunciado": "Un analista de pagos le pide 'acomodar' temporalmente la conciliación para cubrir un error de transferencia a cuenta equivocada:",
                "opciones": {
                    "A": "Le da 48 horas de margen sin reportarlo a Gerencia para que intente recuperar los fondos directamente.",
                    "B": "Deja la partida en tránsito sin mencionar el error en el informe para no perjudicar su expediente laboral.",
                    "C": "Acepta registrarlo como anticipo a proveedor mientras él gestiona la devolución con el banco.",
                    "D": "Rechaza alterar la conciliación, exige transparencia contable y lo orienta a registrar el error y tramitar reverso."
                }
            },
            26: {
                "enunciado": "Al auditar cuentas de inversión nota que los intereses ganados de los últimos tres meses no han sido registrados en libros:",
                "opciones": {
                    "A": "Registra únicamente los intereses del mes actual y deja los dos anteriores para el cierre del ejercicio fiscal.",
                    "B": "Cuantifica los intereses acumulados, solicita los estados de cuenta, asienta el ingreso financiero y regulariza.",
                    "C": "Informa a Contabilidad la existencia de los intereses y espera a que ellos emitan el asiento antes de conciliar.",
                    "D": "Suma el total de intereses como un ajuste único sin desglosar por mes para simplificar el registro contable."
                }
            },
            27: {
                "enunciado": "Al cierre mensual, una cuenta secundaria presenta un descuadre de $15 entre el libro mayor y el estado bancario a las 5:50 p.m.:",
                "opciones": {
                    "A": "Asienta un ajuste menor de $15 en gastos bancarios para cerrar puntual y revisa el origen la semana entrante.",
                    "B": "Extiende la jornada con responsabilidad, rastrea el origen exacto de los $15 y deja el cierre totalmente saneado.",
                    "C": "Deja la diferencia de $15 abierta como partida en tránsito por aclarar para resolverla a primera hora mañana.",
                    "D": "Consulta con Gerencia si autorizan cerrar con la diferencia menor de $15 para no generar horas extras."
                }
            },
            28: {
                "enunciado": "Debe elaborar el informe mensual consolidado de conciliaciones bancarias para auditoría externa y Junta Directiva:",
                "opciones": {
                    "A": "Consolida todas las cuentas, detalla partidas en tránsito por antigüedad, adjunta soportes y propone mejoras de control.",
                    "B": "Entrega únicamente las hojas de conciliación individuales de cada banco en una carpeta para revisión de los auditores.",
                    "C": "Presenta un resumen ejecutivo con los saldos finales conciliados omitiendo el detalle de partidas menores a 30 días.",
                    "D": "Envía el reporte estándar del sistema contable tal como se imprime sin añadir comentarios ni recomendaciones."
                }
            },
            29: {
                "enunciado": "En su relación con otros analistas del área administrativa cuando alguien recibe elogios o ascensos:",
                "opciones": {
                    "A": "Nunca en toda mi vida profesional he sentido la mínima envidia, molestia ni celos por los logros de colegas.",
                    "B": "A veces siento sana aspiración profesional ante méritos ajenos, enfocándome en pulir mi técnica de auditoría.",
                    "C": "Considero que los puestos de conciliación suelen ser menos reconocidos porque solo se notan cuando hay fallas.",
                    "D": "Me concentro estrictamente en mis cuentas sin prestar atención a los reconocimientos de otros compañeros."
                }
            },
            30: {
                "enunciado": "Presidencia le encomienda auditar en reserva una cuenta especial utilizada para pagos internacionales:",
                "opciones": {
                    "A": "Pide apoyo al analista de pagos internacionales para agilizar la ubicación de contratos y transferencias.",
                    "B": "Revisa únicamente las transferencias mayores a $10.000 para entregar un informe rápido a Presidencia.",
                    "C": "Ejecuta la auditoría con sigilo: coteja transferencias, contratos, SWIFT y comisiones, y reporta solo a Presidencia.",
                    "D": "Sugiere a Presidencia asignar esta revisión a un auditor externo para mantener total independencia interna."
                }
            }
        }
    },

    # =========================================================================
    # 08. ANALISTA DE LOGÍSTICA (CJS-LOG) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "08_ANALISTA_DE_LOGISTICA": {
        "codigo": "CJS-LOG",
        "titulo": "EVALUACIÓN PSICOTÉCNICA SITUACIONAL EN LOGÍSTICA, DESPACHO Y CONTROL SADA",
        "instrucciones": "Lea con atención cada situación logística y operativa. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de proceder; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "A las 7:45 a.m. Transporte exige dar salida a dos camiones de ruta larga, pero sus guías SADA siguen en estatus 'En Trámite' en el portal:",
                "opciones": {
                    "A": "Autoriza que salgan hacia la primera parada urbana con la factura mientras usted les envía las guías aprobadas por WhatsApp.",
                    "B": "Imprime la constancia de solicitud en trámite del portal y la anexa a la carpeta para que los choferes puedan arrancar.",
                    "C": "Consulta con el Coordinador de Logística si asume el riesgo operativo de despachar sin guía para no perder la ventana de entrega.",
                    "D": "Frena la salida de ambas unidades recordando que ninguna flota sale sin guía SADA aprobada y prioriza la gestión en portal."
                }
            },
            2: {
                "enunciado": "Al conciliar el inventario físico de rubros regulados contra el sistema SADA, detecta 40 sacos de harina en almacén que no figuran en el portal:",
                "opciones": {
                    "A": "Mantiene los 40 sacos apartados sin facturar durante la semana mientras verifica si aparece una guía de recepción pendiente.",
                    "B": "Levanta auditoría inmediata, rastrea guías no confirmadas en portal y concilia físico vs. teórico antes de emitir nuevos despachos.",
                    "C": "Emite los despachos del día usando el saldo disponible en portal y deja el cuadre de los 40 sacos para el cierre semanal.",
                    "D": "Notifica a Almacén para que ajuste el conteo físico en su hoja interna hasta que SUNAGRO actualice la plataforma."
                }
            },
            3: {
                "enunciado": "Un asesor pide procesar con urgencia una Nota de Crédito por devolución, pero la planilla no tiene la firma de Almacén certificando el reingreso:",
                "opciones": {
                    "A": "Retiene la Nota de Crédito explicando que solo se procesa con soporte de motivo firmado por Almacén y Gerencia Administrativa.",
                    "B": "Llama por teléfono al supervisor de almacén para confirmar verbalmente que la mercancía llegó y procede a cargarla.",
                    "C": "Prepara el borrador de la Nota de Crédito en sistema sin aprobarlo hasta que el asesor traiga el formato firmado.",
                    "D": "Procesa la Nota de Crédito para no afectar la cobranza del cliente y le da 24 horas al asesor para consignar la firma."
                }
            },
            4: {
                "enunciado": "Respecto a su desempeño y autocontrol al cuadrar simultáneamente planes de carga, guías y facturas bajo presión:",
                "opciones": {
                    "A": "Cuando el portal se satura, prefiero delegar la atención a los choferes en un asistente para no perder concentración.",
                    "B": "En ocasiones siento tensión o fatiga ante cierres simultáneos, pero mantengo el orden documental y la calma operativa.",
                    "C": "Jamás en toda mi vida laboral he sentido estrés, apuro ni la mínima duda al armar un plan de carga.",
                    "D": "Priorizo liberar primero los camiones más grandes para descongestionar el patio, aunque deba revisar detalles después."
                }
            },
            5: {
                "enunciado": "Al verificar un Plan de Carga para una gandola de 20 toneladas, nota que los pedidos incluidos exceden en 2.500 kg la capacidad legal de la unidad:",
                "opciones": {
                    "A": "Consulta con el chofer si la unidad aguanta mecánicamente ese excedente dado que el trayecto es mayormente plano.",
                    "B": "Deja salir la carga completa ajustando la distribución sobre los ejes para minimizar el riesgo en las balanzas viales.",
                    "C": "Retira los pedidos de los clientes más pequeños del final de la ruta sin avisar a Ventas para cuadrar el peso rápido.",
                    "D": "Detiene la carga, reestructura el Plan reasignando los 2.500 kg a otra unidad y concilia facturas y guías al tonelaje legal."
                }
            },
            6: {
                "enunciado": "Al entregar facturas confirmadas y libros de cobro a primera hora, dos asesores se niegan a firmar la relación de entrega alegando que van apurados:",
                "opciones": {
                    "A": "Les entrega las facturas para no retrasar su salida a calle y les pide pasar firmando la relación al regresar en la tarde.",
                    "B": "Les entrega las carpetas tomando una foto como respaldo de entrega y anota en la planilla que salieron sin firmar.",
                    "C": "Mantiene la custodia de las facturas, niega la entrega física sin firma formal y notifica a Coordinación de Logística y Ventas.",
                    "D": "Entrega únicamente las facturas de contado y retiene las de crédito hasta que firmen la relación correspondiente."
                }
            },
            7: {
                "enunciado": "Un cliente confirma por teléfono que recibió sus 500 bultos de arroz conformes, pero en la plataforma SADA la guía sigue en estatus 'En Tránsito':",
                "opciones": {
                    "A": "Ingresa al sistema SADA, valida el acta de recepción del cliente y confirma la recepción formal para cerrar el ciclo legal.",
                    "B": "Espera a que el chofer regrese con la guía física sellada al final de la semana para hacer el cierre en el portal.",
                    "C": "Anota la confirmación telefónica en su control interno y cierra todas las guías en tránsito juntas al cierre de mes.",
                    "D": "Le pide al cliente que sea él quien gestione la recepción desde su propio usuario SICA sin intervenir desde oficina."
                }
            },
            8: {
                "enunciado": "Son las 4:45 p.m. (sale a las 5:00 p.m.) y retornan tres camiones con facturas desechadas que deben liquidarse para habilitar la carga nocturna:",
                "opciones": {
                    "A": "Asume la extensión horaria, supervisa las facturas desechadas, liquida en sistema y coordina el reintegro con Almacén.",
                    "B": "Liquida únicamente el camión que tiene más bultos y deja los otros dos para primera hora de mañana.",
                    "C": "Recibe las carpetas físicas para que Almacén descargue la mercancía y deja la liquidación en sistema para mañana.",
                    "D": "Solicita al turno nocturno de almacén que reciba el físico y avisa a Logística que el cierre en sistema saldrá a las 8:00 a.m."
                }
            },
            9: {
                "enunciado": "Sobre la exactitud técnica al cotejar códigos SICA, direcciones fiscales y números de factura en los documentos de movilización:",
                "opciones": {
                    "A": "Jamás en ninguno de mis empleos anteriores he cometido la más mínima imprecisión en un código SICA o número de factura.",
                    "B": "Si la diferencia es solo en una letra de la dirección pero el RIF es correcto, permito el despacho para no atrasar la flota.",
                    "C": "Cuando detecto una discrepancia entre factura y guía, freno el despacho hasta garantizar concordancia total.",
                    "D": "Confío en la validación previa de Facturación y concentro mi revisión únicamente en el peso total y la placa del camión."
                }
            },
            10: {
                "enunciado": "Un asesor pide facturar y emitir guía SADA a un cliente nuevo, pero el RIF entregado no coincide con los datos registrados en el portal SUNAGRO:",
                "opciones": {
                    "A": "Carga el pedido con los datos del portal SUNAGRO para que pase la guía y avisa luego a Facturación del cambio de RIF.",
                    "B": "Consulta si el cliente tiene otra razón social activa en el mismo local para facturarle por allí mientras actualiza su RIF.",
                    "C": "Deja la solicitud en espera hasta fin de semana para que el vendedor regularice la documentación con calma.",
                    "D": "Frena el registro en SADA, solicita al asesor RIF y constancia SICA actualizada y procesa solo con datos verificados."
                }
            },
            11: {
                "enunciado": "Al revisar órdenes de despacho del día nota que Facturación procesó un rubro regulado sin generar la alerta para emisión de guía SADA:",
                "opciones": {
                    "A": "Incluye el pedido en el camión si el destino es dentro de la misma ciudad donde rara vez hay puntos de control vial.",
                    "B": "Devuelve la factura a Facturación para que la anulen y la vuelvan a emitir mañana con la alerta correcta.",
                    "C": "Interviene de inmediato, frena la salida del bulto y tramita la guía SADA requerida antes de cerrar el Plan de Carga.",
                    "D": "Aparta ese rubro en el andén y despacha el resto del pedido del cliente para no incumplir la fecha de entrega."
                }
            },
            12: {
                "enunciado": "Al armar la ruta de reparto, el transportista pide cambiar el orden de entrega del Plan de Carga para atender primero a un comercio conocido:",
                "opciones": {
                    "A": "Le permite ajustar el orden en la calle siempre que entregue el 100% de las facturas asignadas en el día.",
                    "B": "Evalúa geolocalización, tiempos y ventanas de recepción; si no afecta eficiencia ni norma SADA, ajusta el Plan formalmente.",
                    "C": "Rechaza cualquier cambio de inmediato recordando que el Plan de Carga generado por sistema es inmodificable.",
                    "D": "Acepta el cambio si el chofer se compromete por escrito a asumir cualquier retraso en los últimos clientes."
                }
            },
            13: {
                "enunciado": "En el arqueo semanal detecta que una factura entregada a un asesor hace 15 días no aparece cobrada en sistema ni en físico en archivo:",
                "opciones": {
                    "A": "Emite alerta formal a Logística y Ventas con copia de la relación firmada exigiendo el documento físico o su liquidación.",
                    "B": "Llama en privado al asesor para darle 48 horas de plazo antes de reportar el extravío a la Coordinación.",
                    "C": "Solicita a Facturación imprimir una copia de archivo para completar la carpeta mientras Cobranzas verifica con el cliente.",
                    "D": "Anota el faltante en la minuta semanal y espera al cierre de mes para confirmar si el cliente realiza el pago."
                }
            },
            14: {
                "enunciado": "En su relación con jefaturas de logística y auditorías operativas en trabajos anteriores:",
                "opciones": {
                    "A": "He tenido discrepancias sobre asignación de flotas con coordinadores, pero sustenté con costos y acaté la orden final.",
                    "B": "Cuando una instrucción de despacho no me parece óptima, la ejecuto pero dejo constancia por correo de mi desacuerdo.",
                    "C": "Prefiero organizar los planes de carga con autonomía porque conozco al detalle los tiempos reales de cada ruta.",
                    "D": "En todas las empresas donde laboré tuve coordinadores de logística absolutamente perfectos y libres de errores."
                }
            },
            15: {
                "enunciado": "Al cotejar devoluciones de almacén encuentra una factura tachada con 10 cajas descontadas a mano, pero sin formato de soporte de motivo:",
                "opciones": {
                    "A": "Procesa la Nota de Crédito si el chofer y el cliente firmaron al lado de la tachadura en la factura original.",
                    "B": "Deja la liquidación pendiente y devuelve la carpeta al chofer para que regrese al negocio a buscar una carta explicativa.",
                    "C": "Frena la liquidación, valida telefónicamente con el cliente el motivo real y exige a Almacén el informe formal de recepción.",
                    "D": "Aplica el descuento en sistema de forma provisional para cerrar la ruta del chofer y regulariza el formato mañana."
                }
            },
            16: {
                "enunciado": "Un transportista pide firmar su finiquito de ruta, pero no trajo las copias de las guías SADA selladas por tres clientes mayoristas:",
                "opciones": {
                    "A": "Le firma el finiquito con una observación manuscrita dándole plazo hasta el lunes para traer los sellos faltantes.",
                    "B": "Llama a los tres clientes para confirmar que recibieron la carga y, con su confirmación verbal, firma el finiquito.",
                    "C": "Firma el finiquito para no retrasar el pago del flete del transportista y notifica la falta a Logística.",
                    "D": "Niega el finiquito, retiene la liberación del transporte y exige la entrega inmediata de las guías selladas conforme a ley."
                }
            },
            17: {
                "enunciado": "Al generar planes de carga detecta que una factura tiene una dirección fiscal desactualizada que difiere de la guía SADA emitida:",
                "opciones": {
                    "A": "Coordina con Facturación la anulación y refacturación inmediata con la dirección exacta para garantizar concordancia total.",
                    "B": "Anexa una copia del RIF actualizado del cliente a la carpeta del camión para respaldar la diferencia en alcabalas.",
                    "C": "Despacha la unidad si ambas direcciones pertenecen al mismo municipio y solicita actualizar el maestro para el próximo pedido.",
                    "D": "Retira ese pedido del camión y lo reprograma para la semana siguiente sin coordinar corrección inmediata."
                }
            },
            18: {
                "enunciado": "Se cae el internet de la sede a las 2:00 p.m. justo cuando deben emitirse las guías SADA para los despachos de la madrugada:",
                "opciones": {
                    "A": "Abre ticket con el proveedor de internet y avisa a Logística que las guías saldrán apenas regrese la señal.",
                    "B": "Activa contingencia autorizada (datos móviles corporativos o sede alterna) para emitir guías y planes sin paralizar la flota.",
                    "C": "Prepara únicamente los planes de carga en Excel local y deja las guías SADA para emitirlas a las 5:00 a.m. del día siguiente.",
                    "D": "Coordina despachar primero los rubros no regulados y pospone los regulados hasta restablecer el enlace principal."
                }
            },
            19: {
                "enunciado": "Respecto a la confidencialidad de rutas comerciales, volúmenes de clientes y claves de acceso al sistema SADA:",
                "opciones": {
                    "A": "Comparto el usuario de SADA con un asistente de confianza para que pueda avanzar guías cuando estoy en almuerzo.",
                    "B": "Jamás en toda mi vida he sentido interés ni he mirado información operativa ajena a mis funciones.",
                    "C": "Resguardo claves de acceso, planes de carga y relaciones de facturación bajo estricta reserva y control personal.",
                    "D": "Dejo las claves anotadas en un cuaderno en la gaveta de la oficina por si ocurre una emergencia en mi ausencia."
                }
            },
            20: {
                "enunciado": "En las facturas desechadas de una ruta nota que un asesor reportó como 'cliente ilocalizable' a un mayorista antiguo y conocido:",
                "opciones": {
                    "A": "Liquida la factura como desechada respetando el reporte escrito del asesor y reprograma el pedido para la próxima semana.",
                    "B": "Envía un correo al supervisor de ventas señalando la incoherencia para que él investigue con su vendedor.",
                    "C": "Contacta de inmediato al cliente para validar si el camión pasó, coordina reprogramación y reporta la anomalía a Ventas.",
                    "D": "Retiene la liquidación de la ruta completa hasta que el chofer y el asesor aclaren qué ocurrió con ese negocio."
                }
            },
            21: {
                "enunciado": "Al consolidar las guías SADA del día detecta un descuadre de 1.200 kg entre el sistema administrativo y el portal SUNAGRO:",
                "opciones": {
                    "A": "Reporta el total del portal SUNAGRO en el informe gerencial por ser el ente regulador y revisa la diferencia mañana.",
                    "B": "Anota el descuadre como observación al pie del informe diario para que Sistemas verifique el enlace de datos.",
                    "C": "Verifica únicamente las 3 facturas más grandes del día asumiendo que el descuadre de 1.200 kg viene de allí.",
                    "D": "Ejecuta conciliación cruzada ítem por ítem, ubica guías duplicadas o no enlazadas, ajusta el balance y emite informe exacto."
                }
            },
            22: {
                "enunciado": "Un chofer regresa con 15 bultos rotos por mala estiba y pide liquidarlos como 'daño de fábrica' para evitar el descuento:",
                "opciones": {
                    "A": "Le indica que debe hablar directamente con el Gerente de Operaciones para solicitar esa excepción antes de liquidar.",
                    "B": "Inspecciona la mercancía junto a Almacén, levanta acta de daño por mala estiba y tramita el cargo según manual.",
                    "C": "Registra 5 bultos como daño de fábrica y 10 como mala estiba para reducir el impacto económico sobre el chofer.",
                    "D": "Recibe la mercancía sin especificar causa en el acta y deja que Administración decida a quién cargar la merma."
                }
            },
            23: {
                "enunciado": "Al entregar facturas por cobrar a la fuerza de ventas nota que un asesor tiene asignadas facturas de clientes de otra zona:",
                "opciones": {
                    "A": "Reordena la relación, asigna cada cuenta al asesor territorial correcto en sistema y entrega las carpetas saneadas.",
                    "B": "Entrega las facturas tal como salieron del sistema y avisa a los dos vendedores para que se las intercambien entre ellos.",
                    "C": "Retiene esas facturas en oficina y notifica a Facturación para que corrija la zonificación antes de entregarlas.",
                    "D": "Deja que el asesor original las cobre esta semana para no atrasar la recuperación y corrige la zona el próximo mes."
                }
            },
            24: {
                "enunciado": "Sobre el autocontrol emocional ante reclamos airados de transportistas por demoras en la emisión de guías:",
                "opciones": {
                    "A": "Les recuerdo con tono enérgico que el portal gubernamental no depende de mí y que deben esperar su turno en silencio.",
                    "B": "Siento presión ante retrasos y reclamos, pero mantengo la serenidad, firmeza procedimental y trato educado.",
                    "C": "Poseo una templanza infinita; absolutamente ningún conflicto laboral ni problema de despacho me ha molestado jamás.",
                    "D": "Prefiero cerrar la ventanilla de atención y comunicarme con los choferes únicamente a través del jefe de patio."
                }
            },
            25: {
                "enunciado": "El supervisor de almacén pide procesar una Nota de Crédito de $1.500 con su aval verbal porque la administradora está en reunión fuera:",
                "opciones": {
                    "A": "La procesa si el supervisor le envía un mensaje de respaldo por el grupo gerencial de WhatsApp.",
                    "B": "Prepara el borrador en sistema y lo deja en espera de confirmación telefónica de la administradora.",
                    "C": "La emite por ser un monto operativo urgente y solicita la firma regularizadora de la administradora mañana.",
                    "D": "Retiene la emisión en sistema y espera la autorización formal y firma de Gerencia Administrativa según procedimiento."
                }
            },
            26: {
                "enunciado": "Una factura fue desechada porque el camión llegó fuera del horario de recepción pactado con el cliente:",
                "opciones": {
                    "A": "La registra como rechazo general por 'cliente cerrado' para no perjudicar el indicador de puntualidad del transporte.",
                    "B": "Registra la causal exacta en sistema, concilia reingreso con Almacén y alerta a Logística y Ventas para optimizar tiempos.",
                    "C": "Reprograma el despacho para el día siguiente sin levantar novedad formal por tratarse de un retraso puntual.",
                    "D": "Pide al vendedor que convenza al cliente de recibir fuera de horario la próxima vez para evitar devoluciones."
                }
            },
            27: {
                "enunciado": "Debe presentar el informe periódico de actividades logísticas (guías SADA, facturas desechadas, planes y notas de crédito) a Gerencia:",
                "opciones": {
                    "A": "Envía las tablas numéricas con totales acumulados del mes sin incluir análisis de causas ni propuestas.",
                    "B": "Consolida efectividad de despacho, detalle de desechadas por causal, balance SADA y propuestas de optimización.",
                    "C": "Destaca principalmente el volumen movilizado y agrupa las facturas desechadas en un solo porcentaje general.",
                    "D": "Adjunta los reportes automáticos exportados del sistema administrativo tal como salen para mayor rapidez."
                }
            },
            28: {
                "enunciado": "Al entregar carpetas de despacho a primera hora nota que la placa del camión en el Plan de Carga difiere de la guía SADA:",
                "opciones": {
                    "A": "Detiene la entrega, verifica la unidad física en andén, corrige el documento discrepante y asegura concordancia al 100%.",
                    "B": "Corrige únicamente el Plan de Carga interno si la placa de la guía SADA sí coincide con el camión físico.",
                    "C": "Consulta con el chofer cuál vehículo va a manejar realmente y anota la aclaratoria sellada detrás del Plan de Carga.",
                    "D": "Deja salir el camión si la cédula del chofer coincide y tramita la corrección del Plan en el transcurso de la mañana."
                }
            },
            29: {
                "enunciado": "En su relación con otros compañeros de operaciones cuando alguien recibe un reconocimiento por desempeño:",
                "opciones": {
                    "A": "Nunca en toda mi vida profesional he sentido el menor recelo, molestia ni envidia ante felicitaciones a colegas.",
                    "B": "A veces siento sana emulación ante logros ajenos, enfocándome en perfeccionar mis controles y mantener cero multas.",
                    "C": "Considero que el trabajo documental de logística suele ser menos visible que el esfuerzo físico en el patio.",
                    "D": "Me concentro estrictamente en mis indicadores de despacho sin comparar mi avance con el de otros compañeros."
                }
            },
            30: {
                "enunciado": "Presidencia le encomienda una auditoría confidencial sobre facturas desechadas y devoluciones de los últimos dos meses:",
                "opciones": {
                    "A": "Solicita a los supervisores de ventas un resumen previo de sus devoluciones para cruzarlo con la data del sistema.",
                    "B": "Audita únicamente las facturas desechadas mayores a $1.000 para entregar conclusiones rápidas a Presidencia.",
                    "C": "Ejecuta la auditoría con sigilo: coteja desechadas vs. reingresos físicos y justificaciones, y reporta solo a Presidencia.",
                    "D": "Sugiere a Presidencia que Auditoría Interna lidere la revisión para evitar roces con sus compañeros de Logística."
                }
            }
        }
    },

    # =========================================================================
    # 09. ANALISTA DE SISTEMA SADA (CJS-SAD) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "09_ANALISTA_DE_SISTEMA_SADA": {
        "codigo": "CJS-SAD",
        "titulo": "EVALUACIÓN PSICOTÉCNICA SITUACIONAL EN SISTEMA SADA Y CONTROL DE DESPACHO",
        "instrucciones": "Lea con atención cada situación laboral y regulatoria. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de actuar; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "A las 7:30 a.m. un chofer foráneo insiste en arrancar porque la guía SADA sigue en trámite y asegura que él pasa sin problema por la alcabala:",
                "opciones": {
                    "A": "Le permite arrancar hacia la estación de servicio cercana mientras usted termina de imprimir la guía y se la lleva un mensajero.",
                    "B": "Le entrega la factura y el comprobante de solicitud en trámite del portal para que respalde la carga en carretera.",
                    "C": "Eleva la decisión al Jefe de Transporte para que sea él quien autorice la salida sin guía si urge el despacho.",
                    "D": "Frena tajantemente la salida recordando que ninguna unidad rueda sin guía SADA aprobada y agiliza la gestión en portal."
                }
            },
            2: {
                "enunciado": "Al cotejar factura contra guía SADA emitida, la factura marca 100 bultos de harina pero la plataforma SADA solo aprobó 80 bultos:",
                "opciones": {
                    "A": "Despacha los 80 bultos aprobados y deja los 20 restantes en almacén con la misma factura para completarlos mañana.",
                    "B": "Retiene el despacho, coordina con Facturación ajustar la factura a 80 bultos o tramita guía complementaria para cuadrar al 100%.",
                    "C": "Anula la guía de 80 bultos y solicita una nueva por 100 esperando que el sistema libere el cupo en el transcurso del día.",
                    "D": "Despacha los 100 bultos anexando un correo interno explicando que los 20 adicionales están en espera de aprobación."
                }
            },
            3: {
                "enunciado": "Al registrar un cliente nuevo en la plataforma SADA, su código SICA aparece 'Bloqueado / Vencido' ante SUNAGRO:",
                "opciones": {
                    "A": "Notifica de inmediato al asesor y al cliente sobre el bloqueo, frenando el pedido hasta su regularización ante SUNAGRO.",
                    "B": "Consulta con Ventas si el cliente tiene una sucursal con SICA activo para facturarle allí y que luego él traslade la carga.",
                    "C": "Despacha únicamente los productos no regulados del pedido y deja los rubros SADA en espera sin avisar aún a Gerencia.",
                    "D": "Intenta registrar la solicitud como venta al detal sin código SICA para no perder la facturación del día."
                }
            },
            4: {
                "enunciado": "Respecto a su desempeño operando plataformas gubernamentales lentas o intermitentes en horas de cierre:",
                "opciones": {
                    "A": "Cuando el portal se cae, prefiero atender tareas administrativas secundarias y revisar la página cada hora.",
                    "B": "He sentido tensión ante caídas de servidores oficiales en cierres, pero mantengo serenidad y aplico contingencia.",
                    "C": "Jamás en toda mi vida laboral he sentido estrés, fatiga ni dudas al clasificar un código arancelario.",
                    "D": "Priorizo emitir las guías de los clientes más grandes apenas abre el portal y dejo los pequeños para el final."
                }
            },
            5: {
                "enunciado": "Un supervisor de ventas pide redirigir una gandola de arroz que ya tiene guía SADA aprobada hacia otro cliente en una ruta distinta:",
                "opciones": {
                    "A": "Emite una carta de autorización membretada de la empresa avalando el cambio de destino para que el chofer la muestre.",
                    "B": "Consulta si el nuevo cliente está en el mismo estado para evaluar si el riesgo vial es bajo antes de anular.",
                    "C": "Deja que el supervisor coordine el desvío bajo su responsabilidad dejando constancia escrita de que usted lo advirtió.",
                    "D": "Rechaza el desvío irregular por riesgo de retención legal y gestiona anulación formal en sistema antes de emitir nueva guía."
                }
            },
            6: {
                "enunciado": "Al armar el Plan de Carga de una ruta mixta, la facturación incluye rubros regulados (SADA) y productos no regulados:",
                "opciones": {
                    "A": "Genera la guía SADA para los rubros regulados y deja que Almacén arme aparte la relación de los no regulados.",
                    "B": "Incluye todos los productos en el borrador SADA por precaución para evitar interpretaciones de fiscales en carretera.",
                    "C": "Discrimina con exactitud los rubros regulados que exigen guía y consolida el Plan de Carga íntegro de toda la unidad.",
                    "D": "Separa los pedidos en dos camiones distintos (uno regulado y otro no regulado) aunque aumente el costo de flete."
                }
            },
            7: {
                "enunciado": "La plataforma SADA sufre una caída nacional a las 4:00 p.m. faltando 6 rutas críticas por emitir para la madrugada:",
                "opciones": {
                    "A": "Monitorea activamente el portal, deja borradores listos en local y coordina con Gerencia y Logística la reprogramación.",
                    "B": "Informa a Logística que no hay sistema y acuerda intentar nuevamente a las 7:00 a.m. del día siguiente.",
                    "C": "Emite las carpetas solo con facturas comerciales para que Almacén cargue los camiones y salgan apenas se aprueben.",
                    "D": "Delega el monitoreo nocturno del portal en el supervisor de guardia para que él emita las guías si vuelve el servicio."
                }
            },
            8: {
                "enunciado": "Son las 5:45 p.m. (sale a las 6:00 p.m.) y el portal SADA restablece servicio, permitiendo sacar las guías pendientes de la mañana:",
                "opciones": {
                    "A": "Asume la extensión horaria con compromiso, procesa las guías pendientes, concilia con facturación y entrega a despacho.",
                    "B": "Procesa únicamente las 2 rutas más lejanas hasta las 6:15 p.m. y deja las rutas cercanas para las 7:00 a.m.",
                    "C": "Emite las guías en el portal y deja que el vigilante o almacenista las imprima y las coteje con las facturas.",
                    "D": "Se retira a las 6:00 p.m. ofreciendo conectarse desde su casa más tarde para enviar las guías en PDF por WhatsApp."
                }
            },
            9: {
                "enunciado": "Sobre la exactitud al digitar RIF, placas de vehículos y pesos en kilogramos dentro del sistema SADA:",
                "opciones": {
                    "A": "Jamás en ninguno de mis empleos anteriores he cometido la más mínima equivocación al digitar un RIF, placa o peso.",
                    "B": "Si la diferencia de peso es menor a 10 kg por el cartón de empaque, la dejo pasar para no anular la guía.",
                    "C": "Al detectar un desfase involuntario entre factura y guía, procedo de inmediato a su corrección y anulación formal.",
                    "D": "Reviso con rigor únicamente el RIF y el producto, confiando en que la placa que envía Transporte siempre está correcta."
                }
            },
            10: {
                "enunciado": "Un transportista cambia de camión a última hora por falla mecánica y pide salir con la guía SADA que tiene la placa del vehículo averiado:",
                "opciones": {
                    "A": "Anexa una constancia de taller firmada por Mantenimiento explicando el cambio de unidad para mostrarla en alcabala.",
                    "B": "Permite la salida si el nuevo camión pertenece a la misma empresa y tiene el mismo chofer asignado en la guía.",
                    "C": "Consulta con el Jefe de Logística si asume la salida con la placa vieja para no perder la ventana de entrega.",
                    "D": "Detiene la unidad, anula y reemite la guía con la placa y datos del nuevo vehículo y actualiza el Plan de Carga."
                }
            },
            11: {
                "enunciado": "Al conciliar las facturas del día nota que un rubro regulado fue facturado sin solicitud de emisión de guía SADA:",
                "opciones": {
                    "A": "Procesa la guía SADA al día siguiente si el cliente es local y ya recibió la mercancía sin novedad en el trayecto.",
                    "B": "Notifica por correo a Facturación para que en futuras emisiones no omitan la alerta, sin detener el despacho actual.",
                    "C": "Alerta de inmediato a Facturación y Almacén, frena la salida del bulto y procesa la guía antes de cargar la unidad.",
                    "D": "Retira ese producto de la carga y envía la factura tachada para que luego emitan nota de crédito."
                }
            },
            12: {
                "enunciado": "Un comerciante pide colocar en la guía SADA la dirección de un galpón nuevo que aún no está registrado en su código SICA fiscal:",
                "opciones": {
                    "A": "Coloca la dirección fiscal en el campo oficial y anota el galpón nuevo en el campo de observaciones para ayudar al chofer.",
                    "B": "Rechaza la solicitud recordando que SUNAGRO exige coincidencia con la dirección fiscal y orienta a actualizar su SICA.",
                    "C": "Acepta por única vez si el cliente entrega una carta de responsabilidad asumiendo cualquier multa en alcabala.",
                    "D": "Sugiere al vendedor entregar el pedido en la dirección fiscal y que el cliente lo traslade luego por su cuenta."
                }
            },
            13: {
                "enunciado": "El sistema administrativo facturó 2.000 kg de azúcar, pero el portal SADA solo permite emitir guía por cupo de 1.500 kg:",
                "opciones": {
                    "A": "Emite guía por 1.500 kg, coordina con Facturación el ajuste o nota de crédito por los 500 kg y alinea el Plan de Carga.",
                    "B": "Emite dos guías separadas (una de 1.500 kg y otra de 500 kg a nombre de un comercio vecino) para despachar todo hoy.",
                    "C": "Retiene el pedido completo de 2.000 kg hasta que el cliente gestione ampliación de cupo ante SUNAGRO.",
                    "D": "Despacha los 1.500 kg con guía y deja los 500 kg facturados en almacén para enviarlos en el próximo ciclo de cupo."
                }
            },
            14: {
                "enunciado": "En su relación con jefaturas de operaciones frente a exigencias de velocidad vs. cumplimiento regulatorio SADA:",
                "opciones": {
                    "A": "He tenido debates técnicos sobre tiempos de despacho con gerentes, defendiendo la providencia SADA con respeto.",
                    "B": "Cuando Gerencia presiona por velocidad, prefiero ejecutar su instrucción dejando constancia escrita de mi advertencia.",
                    "C": "A veces las áreas comerciales no miden el riesgo legal de SUNAGRO, por lo que prefiero mantener controles rígidos sin ceder.",
                    "D": "En todas las empresas donde laboré tuve gerentes de operaciones absolutamente perfectos y libres de fallas."
                }
            },
            15: {
                "enunciado": "Al revisar el archivo diario nota que faltan las copias firmadas y selladas de recepción de tres camiones que regresaron ayer:",
                "opciones": {
                    "A": "Envía un recordatorio por WhatsApp a los tres choferes para que traigan las copias en su próximo viaje.",
                    "B": "Anota el pendiente en el archivo y espera hasta el cierre semanal para verificar si aparecen en las carpetas de liquidación.",
                    "C": "Levanta reporte de no conformidad, exige a Logística y choferes entrega inmediata de guías finiquitadas y alerta a Gerencia.",
                    "D": "Confirma telefónicamente con los clientes que recibieron la carga y cierra las guías en el portal sin tener el sello físico."
                }
            },
            16: {
                "enunciado": "Un asesor pide emitir de urgencia una guía SADA para un pedido que aún no ha sido facturado ni liberado por Crédito:",
                "opciones": {
                    "A": "Deja el borrador cargado en el portal SADA sin aprobar para ganar tiempo mientras Crédito libera la orden.",
                    "B": "Emite la guía si el supervisor de ventas confirma por mensaje que el cliente es solvente y facturarán en 10 minutos.",
                    "C": "Consulta con Facturación el número correlativo estimado para adelantar la guía y evitar colas en el portal.",
                    "D": "Niega la solicitud ratificando que toda guía SADA exige orden facturada y autorizada conforme al manual."
                }
            },
            17: {
                "enunciado": "A primera hora detecta que por un doble clic se emitieron dos guías SADA con distinto correlativo para la misma factura:",
                "opciones": {
                    "A": "Anula de inmediato la guía duplicada en el portal, documenta la causal técnica y archiva el comprobante de anulación.",
                    "B": "Guarda la segunda guía sin entregarla al chofer y espera a que venza automáticamente a las 48 horas en el portal.",
                    "C": "Entrega ambas guías al archivo con una nota aclaratoria para evitar elevar el indicador de guías anuladas del mes.",
                    "D": "Reasigna la segunda guía a otro pedido similar del mismo día para aprovechar el correlativo ya generado."
                }
            },
            18: {
                "enunciado": "Se presenta una inspección imprevista de funcionarios de SUNAGRO en el andén de despacho de la empresa:",
                "opciones": {
                    "A": "Pide a los fiscales esperar en recepción mientras llama a Gerencia General y revisa que no haya carpetas incompletas.",
                    "B": "Atiende con aplomo profesional, suministra planes de carga, guías SADA vigentes y facturas en regla, y reporta a Gerencia.",
                    "C": "Delega la atención al Jefe de Almacén mientras usted imprime desde su oficina el historial completo del portal.",
                    "D": "Detiene inmediatamente la carga de todos los camiones en el patio hasta que los funcionarios culminen la inspección."
                }
            },
            19: {
                "enunciado": "Sobre la custodia de usuarios, contraseñas y certificados digitales del portal SADA de la empresa:",
                "opciones": {
                    "A": "Comparto el acceso con el Jefe de Logística para que pueda emitir guías de emergencia los fines de semana.",
                    "B": "Jamás en toda mi vida he sentido la mínima curiosidad por mirar un registro comercial o fiscal ajeno.",
                    "C": "Resguardo usuario, contraseñas y certificados bajo estricta reserva y protocolos de seguridad informática.",
                    "D": "Mantengo la sesión del portal guardada en el navegador de mi computadora de oficina para agilizar el ingreso matutino."
                }
            },
            20: {
                "enunciado": "Al revisar el Plan de Carga nota que el peso total cargado en plataforma excede la capacidad legal autorizada del camión:",
                "opciones": {
                    "A": "Reduce el peso declarado en el Plan interno dejando la guía SADA intacta para no repetir el trámite en el portal.",
                    "B": "Consulta con el chofer si la suspensión del camión soporta el exceso en un recorrido corto antes de modificar.",
                    "C": "Coordina con Almacén y Logística redistribuir la carga en otra unidad, ajusta el Plan y emite guías al peso legal.",
                    "D": "Deja salir el camión si el excedente es menor al 10% de la capacidad nominal para no retrasar a los clientes."
                }
            },
            21: {
                "enunciado": "Por un fallo de sincronización, el sistema administrativo no actualiza los números de factura en el módulo de enlaces SADA:",
                "opciones": {
                    "A": "Pausa la emisión de guías hasta que Sistemas restablezca la sincronización automática para evitar errores de tipeo.",
                    "B": "Emite las guías colocando el número de pedido interno en lugar de la factura y luego solicita corrección a Sistemas.",
                    "C": "Procesa únicamente las rutas foráneas de forma manual y deja las locales en espera del enlace automático.",
                    "D": "Ejecuta conciliación manual uno a uno en el portal oficial, documenta en control de despacho y abre ticket urgente."
                }
            },
            22: {
                "enunciado": "Un cliente llama indicando que el camión llegó tarde por falla vial y la guía SADA venció su vigencia de 48 horas:",
                "opciones": {
                    "A": "Le pide al cliente recibir la carga igualmente ya que el camión ya superó las alcabalas y está en su puerta.",
                    "B": "Gestiona anulación y reemisión por vigencia expirada en portal, coordina con el chofer y envía la nueva guía digital.",
                    "C": "Envía un correo formal al cliente justificando el retraso vial para que lo anexe a la guía vencida en su archivo.",
                    "D": "Ordena al chofer regresar a la planta con la carga completa para emitir una nueva factura y guía mañana."
                }
            },
            23: {
                "enunciado": "Al auditar pedidos del día detecta que una pasta alimenticia tiene asignado un código arancelario SADA equivocado en el catálogo:",
                "opciones": {
                    "A": "Emite las guías del día con el código actual para no frenar despacho y solicita a Sistemas corregirlo mañana.",
                    "B": "Corrige la codificación en el catálogo regulatorio, valida conciliación de inventario y emite bajo la descripción exacta.",
                    "C": "Saca esa referencia de los pedidos de hoy hasta que Compras confirme el código arancelario oficial.",
                    "D": "Cambia el código manualmente solo en el portal SADA dejando el catálogo interno para revisión mensual."
                }
            },
            24: {
                "enunciado": "Sobre el autocontrol cuando se acumulan varios camiones en el andén presionando por sus guías:",
                "opciones": {
                    "A": "Atiendo primero a los choferes que tienen rutas más largas aunque otros hayan llegado antes a la ventanilla.",
                    "B": "Siento alta exigencia cuando coinciden varias flotas, pero mantengo orden secuencial, precisión y calma operativa.",
                    "C": "Poseo una serenidad inalterable; ningún retraso de plataforma ni reclamo de choferes me ha causado estrés jamás.",
                    "D": "Acelero el ritmo de carga de datos omitiendo la segunda revisión visual para descongestionar el patio rápido."
                }
            },
            25: {
                "enunciado": "Un supervisor de operaciones sugiere omitir guías SADA en despachos locales cortos para agilizar la salida matutina:",
                "opciones": {
                    "A": "Acepta aplicarlo únicamente en entregas menores a 50 kg dentro de la misma parroquia donde no hay alcabalas.",
                    "B": "Le pide que solicite esa excepción por correo a Gerencia General y, si la aprueban, comienza a aplicarla.",
                    "C": "Emite una sola guía global a nombre de la distribuidora para cubrir varios clientes locales y ahorrar tiempo.",
                    "D": "Rechaza la propuesta por ilegal, reafirma la obligatoriedad para evitar decomisos y reporta la situación a Gerencia."
                }
            },
            26: {
                "enunciado": "Al cierre de la jornada nota que una guía SADA emitida a las 8:00 a.m. no se usó porque el cliente canceló el pedido antes de cargar:",
                "opciones": {
                    "A": "La deja abierta en el portal esperando que el sistema la venza automáticamente al cumplirse las 48 horas.",
                    "B": "Procesa la anulación inmediata en el portal dentro del plazo legal, asienta justificación y archiva comprobante.",
                    "C": "Consulta con Ventas si el cliente reactivará el pedido mañana para aprovechar la misma guía antes de anularla.",
                    "D": "La anula al final de la semana junto con el resto de incidencias para llevar un solo lote de anulaciones."
                }
            },
            27: {
                "enunciado": "Debe elaborar el informe periódico de guías SADA emitidas diariamente para la Gerencia de Operaciones:",
                "opciones": {
                    "A": "Envía el resumen total de guías emitidas en el mes y el porcentaje de cumplimiento de salidas a tiempo.",
                    "B": "Consolida guías emitidas, anuladas, kilogramos por rubro regulado, tiempos de respuesta y contingencias de portal.",
                    "C": "Exporta el listado crudo del portal SUNAGRO en Excel y lo remite directamente sin resumen ejecutivo.",
                    "D": "Reporta únicamente las novedades o caídas del portal asumiendo que los días normales no requieren detalle."
                }
            },
            28: {
                "enunciado": "Al entregar documentación de despacho nota que la factura tiene un error en el RIF del cliente, pero la guía SADA tiene el RIF correcto:",
                "opciones": {
                    "A": "Coordina con Facturación corregir de inmediato la factura para que ambos documentos coincidan al 100% antes de salir.",
                    "B": "Anexa copia del RIF del cliente a la carpeta para demostrar en carretera cuál es el número correcto y libera la unidad.",
                    "C": "Permite la salida porque la guía SADA (documento de movilización) está correcta y pide refacturar luego.",
                    "D": "Retira ese pedido de la ruta y lo reprograma para el día siguiente sin gestionar la corrección en el acto."
                }
            },
            29: {
                "enunciado": "En su relación con otros analistas de la empresa cuando reciben reconocimientos por su gestión:",
                "opciones": {
                    "A": "Nunca en toda mi vida profesional he sentido el menor recelo, molestia ni envidia por felicitaciones a colegas.",
                    "B": "A veces siento sana emulación ante méritos ajenos, enfocándome en blindar la empresa contra sanciones y agilizar salidas.",
                    "C": "Considero que el trabajo regulatorio SADA solo se nota cuando hay problemas y rara vez se reconoce cuando todo fluye.",
                    "D": "Me concentro estrictamente en mis trámites regulatorios sin prestar atención a los reconocimientos de otras áreas."
                }
            },
            30: {
                "enunciado": "Presidencia le encomienda auditar en reserva el histórico de guías SADA anuladas del último trimestre para medir riesgos de sanción:",
                "opciones": {
                    "A": "Pide al equipo de Facturación un listado previo de notas de crédito para agilizar el cruce sin explicar el motivo.",
                    "B": "Revisa únicamente las anulaciones de los últimos 30 días por ser las de mayor riesgo ante una inspección cercana.",
                    "C": "Ejecuta la auditoría con sigilo: concilia anuladas vs. notas de crédito y justificaciones, y reporta solo a Presidencia.",
                    "D": "Sugiere a Presidencia que el departamento Legal revise las anulaciones para dar un dictamen jurídico formal."
                }
            }
        }
    },

    # =========================================================================
    # 11. ASESOR DE VENTAS (IPC-T) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "11_ASESOR_DE_VENTAS": {
        "codigo": "IPC-T",
        "titulo": "EVALUACIÓN PSICOTÉCNICA ASESOR DE VENTAS",
        "instrucciones": "Lea atentamente cada una de las 30 situaciones. Marque con una equis [ X ] una sola opción (A, B, C o D) por cada pregunta. Todas las opciones representan formas reales de reaccionar en la calle; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "Al llegar a un negocio clave de la ruta, el encargado le dice molesto que está recibiendo otro proveedor y que hoy no lo va a atender:",
                "opciones": {
                    "A": "Le pide permiso brevemente para chequear inventario en anaquel y dejarle un pedido sugerido en caja mientras él se desocupa.",
                    "B": "Le recuerda amablemente que el camión solo despacha esa zona mañana y que necesita al menos el pedido básico para no dejarlo sin stock.",
                    "C": "Agradece la atención, le deja su número de WhatsApp para que le escriba si necesita algo y continúa con el resto de la ruta.",
                    "D": "Espera en la entrada del local el tiempo que sea necesario hasta que el encargado termine, aunque sacrifique dos visitas posteriores."
                }
            },
            2: {
                "enunciado": "Cuando lleva tres días seguidos con ventas bajas y varios clientes le rechazan pedidos en la calle:",
                "opciones": {
                    "A": "Reduzco el ritmo un par de horas para despejar la mente y retomar la ruta al día siguiente con mejor actitud.",
                    "B": "Jamás he sentido cansancio, duda ni desánimo ante una mala racha de ventas.",
                    "C": "Reviso qué productos no están rotando, ajusto el discurso de cierre y continúo el recorrido aunque sienta desgaste.",
                    "D": "Me concentro únicamente en los 4 o 5 clientes de confianza que siempre compran para asegurar algo de volumen."
                }
            },
            3: {
                "enunciado": "La gerencia fija una cuota mensual un 25% por encima de lo que usted vendió el mes pasado en su zona:",
                "opciones": {
                    "A": "Presenta un informe inmediato a su supervisor demostrando con histórico que la zona no da para ese volumen y solicita ajuste.",
                    "B": "Negocia con sus 3 clientes más grandes para cargarles inventario extra a fin de mes con compromiso de apoyarlos luego.",
                    "C": "Mantiene su rutina habitual de visitas sabiendo que, si el mercado está lento, la gerencia evaluará el esfuerzo general.",
                    "D": "Desglosa la cuota por cliente, planifica reactivación de códigos inactivos y empuja líneas secundarias para cerrar la brecha."
                }
            },
            4: {
                "enunciado": "Su supervisor exige visitar 18 clientes diarios, pero usted comprueba que visitando 12 con más calma vende un 10% más:",
                "opciones": {
                    "A": "Sigue visitando 12 clientes con atención profunda y a fin de mes le demuestra al supervisor con resultados que su método es superior.",
                    "B": "Ajusta sus tiempos de visita para cumplir los 18 clientes exigidos, priorizando la eficiencia sin descuidar a los compradores clave.",
                    "C": "Visita presencialmente los 12 más rentables y contacta por llamada o WhatsApp a los otros 6 para completar el reporte diario.",
                    "D": "Cumple los 18 clientes pasando rápido por los últimos 6 solo para registrar la asistencia en la ruta."
                }
            },
            5: {
                "enunciado": "Un cliente habitual tiene una factura vencida hace 8 días y le pide montar un pedido urgente prometiendo cancelar todo el viernes:",
                "opciones": {
                    "A": "Le explica la política de crédito, negocia un abono inmediato a la deuda vencida y monta el pedido sujeto a liberación de cobranzas.",
                    "B": "Le indica que no puede tomarle el pedido hasta que cancele el 100% de la factura vencida y se retira para evitar compromisos.",
                    "C": "Toma el pedido y le pide al supervisor que lo libere por excepción confiando en el historial de pagos del comerciante.",
                    "D": "Le sugiere facturar el pedido urgente de contado a nombre de un familiar o sucursal del cliente mientras libera su código."
                }
            },
            6: {
                "enunciado": "El camión de reparto se retrasa y no entrega a tiempo a 3 clientes clave, quienes le reclaman molestos por teléfono:",
                "opciones": {
                    "A": "Les explica con sinceridad que el retraso es del departamento de despacho y les facilita el contacto de logística para mayor rapidez.",
                    "B": "Espera a tener confirmación exacta del chofer antes de devolverles la llamada para no darles fechas falsas.",
                    "C": "Se disculpa en nombre de la empresa y les promete prioridad absoluta y un obsequio promocional en el próximo despacho.",
                    "D": "Atiende el reclamo de inmediato, valida el estatus real con logística y les comunica una solución concreta con hora estimada."
                }
            },
            7: {
                "enunciado": "Ante decisiones comerciales o de ruta con las que no está de acuerdo:",
                "opciones": {
                    "A": "Expreso mi desacuerdo de frente en la reunión de equipo para que se escuche la realidad de la calle.",
                    "B": "Aunque a veces me cuesta compartir ciertas decisiones, mantengo el autocontrol y canalizo mis observaciones con datos en privado.",
                    "C": "Nunca me he molestado ni he tenido la más mínima fricción con un jefe o compañero en ningún empleo.",
                    "D": "Prefiero guardar silencio y ejecutar exactamente lo que indican para evitar roces innecesarios."
                }
            },
            8: {
                "enunciado": "Son las 3:30 p.m., ya superó el 110% de su meta del día y aún le quedan 4 clientes pequeños programados en una zona apartada:",
                "opciones": {
                    "A": "Los llama por teléfono para verificar si requieren reposición y así evitar el traslado innecesario si no van a comprar.",
                    "B": "Aprovecha el tiempo restante para adelantar cobranzas y organizar pedidos de sus clientes grandes del día siguiente.",
                    "C": "Completa las 4 visitas presenciales programadas para cuidar la cobertura numérica y prevenir que entre la competencia.",
                    "D": "Visita solo a los 2 que históricamente compran más seguido y reprograma a los otros 2 para la próxima semana."
                }
            },
            9: {
                "enunciado": "Al llegar a un comercio, nota que la competencia colocó sus productos dentro del exhibidor asignado a su empresa:",
                "opciones": {
                    "A": "Retira cuidadosamente los productos de la competencia, los coloca en el anaquel vecino y repone de inmediato los de su marca.",
                    "B": "Conversa con el encargado destacando la rotación y margen de su portafolio para acordar la reorganización exclusiva del exhibidor.",
                    "C": "Toma evidencia fotográfica y la envía a su supervisor para que gerencia evalúe si retira el equipo sin generar roce directo.",
                    "D": "Reorganiza sus productos al frente para ganar visibilidad sin tocar la mercancía de la competencia para evitar molestias."
                }
            },
            10: {
                "enunciado": "En relación con los procedimientos internos y normas administrativas de la empresa:",
                "opciones": {
                    "A": "Jamás he cometido un error ni he incumplido una sola norma en ninguno de mis trabajos anteriores.",
                    "B": "Las normas son una guía útil, pero en ventas de calle a veces hay que flexibilizarlas para no perder un buen negocio.",
                    "C": "Sigo los protocolos establecidos con disciplina, y cuando surge una excepción operativa la consulto antes de actuar.",
                    "D": "Cumplo estrictamente las normas que audita la empresa y manejo con criterio propio los detalles menores del día a día."
                }
            },
            11: {
                "enunciado": "Un compañero de ruta sufre una avería en su vehículo y le pide que pase cobrando dos facturas en efectivo de su zona que le quedan de paso:",
                "opciones": {
                    "A": "Se excusa explicando que cada asesor es responsable exclusivo de su cartera y no puede mezclar cobranzas ajenas.",
                    "B": "Lo apoya de inmediato recogiendo el dinero con recibo provisional y se lo entrega al final de la tarde para que él liquide.",
                    "C": "Le ofrece acercarle el repuesto o ayudarlo con el vehículo, pero prefiere no tocar dinero de clientes que no conoce.",
                    "D": "Consulta y valida primero con el supervisor; con su autorización y recibo oficial, realiza el cobro sin afectar su propia ruta."
                }
            },
            12: {
                "enunciado": "La empresa lanza un producto nuevo de baja rotación y exige activarlo en el 80% de los clientes de la ruta:",
                "opciones": {
                    "A": "Lo presenta en cada negocio con argumentos de margen, sugerencia de exhibición y propuesta de prueba con bajo riesgo.",
                    "B": "Negocia con los clientes de confianza incluirles una unidad mínima dentro de su pedido habitual para ayudarle con la activación.",
                    "C": "Se enfoca en colocarlo en los comercios de mayor tráfico donde tiene mejor salida para asegurar el volumen aunque no llegue al 80%.",
                    "D": "Ofrece el producto solo a los clientes que pregunten por novedades para evitar reclamos posteriores por mercancía lenta."
                }
            },
            13: {
                "enunciado": "Su supervisor le hace un llamado de atención formal por entregar sus reportes diarios 40 minutos después de la hora pautada:",
                "opciones": {
                    "A": "Le explica que el retraso se debe a que prioriza atender bien a los últimos clientes de la ruta antes de sentarse a reportar.",
                    "B": "Acepta la observación en el momento, aunque considera que el horario de cierre debería ser más flexible para la fuerza de ventas.",
                    "C": "Asume su responsabilidad sin excusas y reorganiza su cierre de jornada para enviar los reportes puntualmente todos los días.",
                    "D": "Propone enviar un pre-cierre aproximado a la hora pautada y completar los datos definitivos al día siguiente."
                }
            },
            14: {
                "enunciado": "Durante tres días seguidos hay lluvias fuertes y fallas viales que impiden el acceso normal a la mitad de su territorio:",
                "opciones": {
                    "A": "Atiende los clientes cercanos al casco central y espera a que escampe para intentar entrar a las zonas afectadas.",
                    "B": "Replantea la ruta atacando zonas accesibles, gestiona pedidos telefónicos con los clientes aislados y coordina despachos alternos.",
                    "C": "Reporta la contingencia climática al supervisor y dedica la jornada a gestionar cobranzas y pedidos por WhatsApp desde casa.",
                    "D": "Intenta recorrer la ruta original como esté, aunque solo logre visitar a un par de clientes por los retrasos en la vía."
                }
            },
            15: {
                "enunciado": "Al cobrar una factura en divisas, un cliente frecuente le entrega un billete de $20 con una rasgadura pequeña que caja no acepta:",
                "opciones": {
                    "A": "Le explica con tacto la política de recepción de divisas y le solicita cambiarlo por otro billete o completar por transferencia/pago móvil.",
                    "B": "Le recibe el billete para no incomodar al cliente y lo cambia con dinero propio antes de entregar la liquidación en caja.",
                    "C": "Le indica que no puede recibirlo y deja ese saldo de $20 pendiente para que se lo cancele en la próxima visita.",
                    "D": "Lo recibe junto al resto del fajo esperando que en la revisión rápida de caja no pongan objeción por ser un daño menor."
                }
            },
            16: {
                "enunciado": "Al reflexionar sobre su relación con jefes y supervisores en trabajos anteriores:",
                "opciones": {
                    "A": "He tenido diferencias técnicas con superiores, pero siempre las conversé con respeto y acaté la directriz final.",
                    "B": "A veces costaba alinear criterios porque desde oficina no siempre se percibe la realidad cambiante de la calle.",
                    "C": "Me desempeño mejor cuando me fijan metas claras y me dejan trabajar con total autonomía sin supervisión constante.",
                    "D": "En todos mis empleos anteriores tuve jefes perfectos con los que jamás existió el más mínimo desacuerdo."
                }
            },
            17: {
                "enunciado": "Un cliente histórico amenaza con pasarse a la competencia si usted no le extiende el crédito de 7 a 15 días de inmediato:",
                "opciones": {
                    "A": "Le ofrece gestionar el pedido hoy y comprometerse a conseguirle los 15 días de plazo para no perder la cuenta.",
                    "B": "Le explica que la política es de 7 días y que lamentablemente no puede hacer nada si decide comprarle a otro proveedor.",
                    "C": "Le plantea dividir el pedido en dos facturas con fechas distintas para darle respiro financiero sin alterar el sistema.",
                    "D": "Defiende la propuesta de valor (frecuencia, margen, servicio), mantiene la norma e involucra al supervisor para evaluar una alternativa formal."
                }
            },
            18: {
                "enunciado": "Almacén notifica quiebre de stock del producto líder que representa el 40% de sus ventas semanales:",
                "opciones": {
                    "A": "Informa a los clientes del quiebre de inventario y toma pre-órdenes para despachar apenas llegue la reposición.",
                    "B": "Dedica esos días principalmente a labores de cobranza y recuperación de cartera mientras se normaliza el stock.",
                    "C": "Redirige la estrategia comercial impulsando productos sustitutos y líneas de mayor margen para sostener la facturación.",
                    "D": "Solicita al supervisor ajustar temporalmente la cuota semanal en proporción al producto agotado."
                }
            },
            19: {
                "enunciado": "La empresa implementa una aplicación con rastreo GPS en tiempo real para auditar las visitas en la ruta:",
                "opciones": {
                    "A": "La utiliza normalmente, aunque considera que el verdadero indicador de un vendedor son sus ventas y no su ubicación.",
                    "B": "Adopta la herramienta con disciplina y aprovecha el registro de tiempos y cobertura para optimizar su recorrido diario.",
                    "C": "Registra las visitas en la aplicación al mediodía y al final de la tarde para ahorrar batería y datos móviles durante el recorrido.",
                    "D": "Propone en reunión sustituir el GPS por fotos de fachada enviadas al grupo de WhatsApp para evitar fallas de señal."
                }
            },
            20: {
                "enunciado": "Si usted comete un error al cargar un código o precio en el pedido de un cliente:",
                "opciones": {
                    "A": "Intento resolverlo discretamente con facturación antes de que salga el camión para que el cliente ni el supervisor se enteren.",
                    "B": "Jamás me he equivocado al tomar un código, cantidad o precio en toda mi trayectoria laboral.",
                    "C": "Asumo el error con transparencia ante el cliente y la empresa, y gestiono de inmediato la corrección o nota de crédito.",
                    "D": "Le propongo al cliente quedarse con el producto despachado por error ofreciéndole facilidades para evitar el trámite de devolución."
                }
            },
            21: {
                "enunciado": "Al entrar a un negocio, el dueño está en medio de una discusión tensa con un proveedor de otro rubro:",
                "opciones": {
                    "A": "Saluda brevemente desde la puerta para que sepa que llegó y espera a que lo llame para no retrasar su ruta.",
                    "B": "Sigue al negocio más cercano para no perder tiempo y regresa 20 minutos después cuando el ambiente esté más tranquilo.",
                    "C": "Espera con prudencia en un área apartada o aprovecha para revisar el estado de sus anaqueles mientras el comerciante se desocupa.",
                    "D": "Le deja la lista de precios actualizada con el cajero y le pide que le avise por mensaje si requiere pedido hoy."
                }
            },
            22: {
                "enunciado": "La empresa anuncia un bono especial solo si el equipo completo de la región alcanza la meta grupal del mes:",
                "opciones": {
                    "A": "Asegura su sobrecumplimiento individual, comparte tácticas que le funcionan y apoya con consejos a compañeros rezagados.",
                    "B": "Se enfoca al 100% en superar su propia cuota por amplio margen para compensar numéricamente a los que van bajos.",
                    "C": "Cumple su cuota asignada y espera que cada compañero asuma su propia responsabilidad sobre su territorio.",
                    "D": "Propone a la gerencia que el bono se pague de forma individual a quienes sí cumplan su cuota para que sea más justo."
                }
            },
            23: {
                "enunciado": "Un cliente le muestra una factura de la competencia con un 5% de descuento adicional por pronto pago:",
                "opciones": {
                    "A": "Le señala las fallas de entrega o calidad que suele tener esa marca competidora para que valore lo que usted ofrece.",
                    "B": "Analiza con el cliente el costo-beneficio real (rotación, reposición, margen y servicio) y reporta la oferta a inteligencia comercial.",
                    "C": "Le ofrece compensar ese 5% enviándole material POP o priorizando sus despachos sin alterar la lista de precios.",
                    "D": "Le solicita inmediatamente a su supervisor autorización para igualar el 5% de descuento y no perder el pedido."
                }
            },
            24: {
                "enunciado": "Respecto a la motivación y energía diaria en el trabajo de calle:",
                "opciones": {
                    "A": "Mi nivel de energía sube bastante cuando hay buenas promociones o concursos de ventas activos.",
                    "B": "Hay días más exigentes que otros, pero la autodisciplina y el hábito de trabajo me mantienen enfocado en los objetivos.",
                    "C": "Absolutamente todos los días del año me levanto con el 100% de motivación y energía óptima sin excepción.",
                    "D": "Cuando amanecen días complicados en el mercado, prefiero enfocar mi esfuerzo en tareas administrativas y seguimiento telefónico."
                }
            },
            25: {
                "enunciado": "Crédito y Cobranzas bloquea un pedido grande de su mejor cliente por una diferencia pendiente de $8 desde hace 48 horas:",
                "opciones": {
                    "A": "Llama a cobranzas solicitando liberar el pedido por excepción dado que el monto es mínimo frente al volumen del pedido.",
                    "B": "Transfiere los $8 de su cuenta personal para destrabar el sistema rápido y luego se los cobra al cliente en la siguiente visita.",
                    "C": "Le informa al cliente que su pedido está detenido por esa diferencia para que él llame directamente a administración a aclarar.",
                    "D": "Contacta de inmediato al cliente, aclara el origen de los $8, gestiona el pago formal del saldo y tramita la liberación en sistema."
                }
            },
            26: {
                "enunciado": "Falta una hora para el cierre de mes y está a solo un 3% de alcanzar el escalafón más alto de comisiones:",
                "opciones": {
                    "A": "Revisa su cartera, contacta a clientes de alta rotación y cierra un pedido express real con entrega inmediata para cubrir la brecha.",
                    "B": "Cierra su gestión con tranquilidad reconociendo que el escalafón alcanzado ya representa un buen resultado mensual.",
                    "C": "Llama a un cliente amigo para facturarle ese 3% hoy con el acuerdo verbal de que, si no lo vende, le gestiona devolución el día 2.",
                    "D": "Solicita a su supervisor que le acredite un pedido que quedó en tránsito para alcanzar el escalafón por margen mínimo."
                }
            },
            27: {
                "enunciado": "Un comerciante le entrega el pago en efectivo de una factura y le pide que no le haga recibo hoy porque está apurado, ofreciéndole un café y una propina por la atención:",
                "opciones": {
                    "A": "Recibe el dinero, anota el pago en su libreta personal y le lleva el recibo oficial firmado en la visita de la semana siguiente.",
                    "B": "Acepta el café por cortesía, pero le indica que necesita que le firme el recibo aunque tarde un minuto extra.",
                    "C": "Rechaza la propina con amabilidad, emite el recibo oficial en el acto con copia para el cliente y reporta el ingreso a caja el mismo día.",
                    "D": "Le pide que mejor le haga transferencia bancaria directa a la empresa para evitar manejar efectivo sin recibo."
                }
            },
            28: {
                "enunciado": "Un negocio potencial se ha negado a comprarle durante cuatro visitas consecutivas:",
                "opciones": {
                    "A": "Le pregunta directamente al dueño si tiene algún problema personal con la empresa para no seguir haciéndole perder el tiempo.",
                    "B": "Reduce la frecuencia de visita a una vez al mes para concentrar ese tiempo en clientes que sí generan facturación.",
                    "C": "Lo marca como cliente inactivo en el sistema y solicita al supervisor reemplazarlo por un comercio nuevo de la zona.",
                    "D": "Analiza la causa real del rechazo (precio, surtido, horario o proveedor actual), cambia el enfoque de presentación y persiste."
                }
            },
            29: {
                "enunciado": "Cuando otro compañero del equipo lidera el ranking de ventas del mes:",
                "opciones": {
                    "A": "Nunca en mi vida he sentido la más mínima molestia, rivalidad ni comparación ante el éxito de un compañero.",
                    "B": "Analizo si su zona tiene mayor potencial de clientes grandes antes de comparar su resultado con el mío.",
                    "C": "Reconozco su logro con profesionalismo y me motiva a identificar qué buenas prácticas puedo aplicar para superarme.",
                    "D": "Me enfoco estrictamente en mis propios números sin prestar atención a los resultados de los demás vendedores."
                }
            },
            30: {
                "enunciado": "El supervisor le avisa a las 7:30 a.m. que lo acompañará durante toda la jornada para una auditoría de campo:",
                "opciones": {
                    "A": "Ajusta el orden de la ruta para comenzar por los clientes donde tiene mejor relación y asegurar una buena impresión inicial.",
                    "B": "Asume la jornada con naturalidad, ejecuta su rutina real tal como la planificó y aprovecha el espacio para recibir feedback.",
                    "C": "Acepta el acompañamiento, aunque le comenta que la presencia de un supervisor suele cohibir a algunos comerciantes.",
                    "D": "Solicita al supervisor que intervenga él en las negociaciones difíciles del día para mostrarle cómo se manejan."
                }
            }
        }
    },

    # =========================================================================
    # 13. AYUDANTE ALMACÉN Y DESPACHO (CJS-AYAD) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "13_AYUDANTE_ALMACEN_Y_DESPACHO": {
        "codigo": "CJS-AYAD",
        "titulo": "EVALUACIÓN PSICOTÉCNICA SITUACIONAL EN ALMACÉN Y DESPACHO POLIVALENTE",
        "instrucciones": "Lea con atención cada situación laboral en depósito y reparto. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de actuar; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "A media mañana el Jefe de Almacén le pide apoyar una ruta foránea pesada porque un despachador se reportó indispuesto:",
                "opciones": {
                    "A": "Le recuerda que su asignación del día es armado de pedidos en depósito y pregunta si otro compañero puede cubrir la ruta.",
                    "B": "Acepta salir en el camión, pero acuerda con el chofer regresar antes de las 5:00 p.m. para no alterar su horario.",
                    "C": "Sube a la unidad de inmediato sin revisar la guía, confiando en que el chofer ya verificó toda la carga.",
                    "D": "Asume la asignación con disposición, verifica la guía junto al chofer, aborda la unidad y apoya activamente en entregas."
                }
            },
            2: {
                "enunciado": "Al armar un pedido de 30 cajas de galletas, hay un lote abierto que vence en 40 días y otro al fondo que vence en 8 meses:",
                "opciones": {
                    "A": "Toma 15 cajas de cada lote para mezclar fechas y evitar que el cliente reclame por recibir todo con fecha corta.",
                    "B": "Aplica rotación FIFO/PEPS montando prioritariamente el lote de 40 días para evitar mermas y vencimientos.",
                    "C": "Toma el lote de 8 meses si es para un cliente foráneo que tarda más en rotar y deja el de 40 días para clientes locales.",
                    "D": "Consulta primero al chofer cuál lote prefiere llevar para no tener problemas al momento de descargar en el negocio."
                }
            },
            3: {
                "enunciado": "Al entregar 20 bultos en un supermercado, el comerciante nota que 2 empaques vienen rasgados por roce durante el viaje:",
                "opciones": {
                    "A": "Notifica al chofer, asienta el rechazo de los 2 bultos en factura con firma del cliente, resguarda el daño y entrega el resto.",
                    "B": "Le propone al comerciante recibirlos igual si le refuerza los empaques con cinta adhesiva para no devolver carga.",
                    "C": "Retira los 2 bultos dañados al camión sin anotar nada en la factura y le promete reponérselos en la próxima ruta.",
                    "D": "Deja los 20 bultos completos y le indica al cliente que reporte la avería directamente con su asesor de ventas."
                }
            },
            4: {
                "enunciado": "Respecto a su desempeño físico y actitud durante jornadas extensas de carga y reparto en calle:",
                "opciones": {
                    "A": "Cuando el calor o el peso son excesivos, reduzco el ritmo en las últimas paradas para evitar lesiones físicas.",
                    "B": "He sentido calor o cansancio en jornadas pesadas, pero mantengo la energía, el trato cordial y el cuidado de la carga.",
                    "C": "Jamás en toda mi vida he sentido fatiga, sed ni pesadez levantando sacos o bultos pesados.",
                    "D": "Prefiero concentrarme en la carga pesada dentro del almacén donde hay sombra y dejar la calle a los compañeros."
                }
            },
            5: {
                "enunciado": "Al descargar una gandola en el andén, nota una paleta de mayonesa desarmada e inclinada con riesgo de caída:",
                "opciones": {
                    "A": "Pide al montacarguista que la baje rápido con cuidado para rearmarla en el piso del almacén sin atrasar el andén.",
                    "B": "Empuja los bultos inclinados con las manos mientras un compañero le da vuelta con plástico elástico para asegurarla.",
                    "C": "Deja esa paleta para el final de la descarga y avisa al supervisor cuando ya terminen con las demás.",
                    "D": "Detiene la maniobra, señaliza el riesgo, desestiba manualmente desde arriba y rearma en una paleta sana antes de ingresar."
                }
            },
            6: {
                "enunciado": "Al llegar a un comercio cerrado por hora de almuerzo, el chofer sugiere dejar los 15 bultos en el local vecino de confianza:",
                "opciones": {
                    "A": "Acepta dejarlos en el local vecino si el encargado firma la factura colocando su número de cédula y teléfono.",
                    "B": "Llama al asesor de ventas y, si él autoriza verbalmente, deja la mercancía en el negocio de al lado para no perder tiempo.",
                    "C": "Recuerda que no se entrega sin acuse del titular, resguarda la carga en el camión, notifica a Logística y reprograma al cierre.",
                    "D": "Espera estacionado frente al local durante la hora completa de almuerzo aunque se retrasen las últimas entregas."
                }
            },
            7: {
                "enunciado": "Al regresar de la ruta en la tarde, el camión trae cartón de retorno, cajas vacías y 3 bultos devueltos por clientes:",
                "opciones": {
                    "A": "Descarga cartón en reciclaje, entrega devoluciones al Jefe de Almacén para chequeo y coopera en la limpieza del furgón.",
                    "B": "Descarga únicamente los 3 bultos devueltos para que los registren y deja el cartón y barrido para la mañana siguiente.",
                    "C": "Acomoda todo cerca de la compuerta del camión para que el turno nocturno de almacén lo baje al cargar la ruta nueva.",
                    "D": "Entrega los bultos devueltos al chofer para que él liquide todo junto en oficina mientras usted se cambia para salir."
                }
            },
            8: {
                "enunciado": "Son las 4:50 p.m. (sale a las 5:00 p.m.) y falta culminar la carga de un camión que sale a las 5:00 a.m. hacia una ruta lejana:",
                "opciones": {
                    "A": "Asume la extensión con compromiso, apoya en el montaje y zunchado final y deja la unidad lista para la madrugada.",
                    "B": "Ayuda hasta las 5:00 p.m. en punto y entrega el pendiente al compañero de guardia para no exceder su horario.",
                    "C": "Pregunta primero al supervisor si las horas extras serán remuneradas antes de decidir si continúa cargando.",
                    "D": "Acelera el montaje apilando rápido sin zunchar completamente para terminar a las 5:05 p.m. y que el chofer asegure mañana."
                }
            },
            9: {
                "enunciado": "Sobre la atención al detalle al cotejar descripciones, sabores y cantidades contra la factura antes de bajar mercancía:",
                "opciones": {
                    "A": "Jamás en ninguno de mis empleos anteriores he confundido un código ni contado mal un bulto en toda mi vida.",
                    "B": "Confío en el conteo que ya hizo Almacén al cargar el camión y solo cuento el total de bultos al entregar al cliente.",
                    "C": "Verifico descripción, sabor, presentación y cantidad física contra factura antes de entregar en el negocio del cliente.",
                    "D": "Reviso con detalle solo en clientes mayoristas grandes y confío en la vista rápida en bodegas pequeñas."
                }
            },
            10: {
                "enunciado": "Un comerciante le ofrece $10 de propina si le baja una caja de atún adicional que supuestamente sobró en el camión:",
                "opciones": {
                    "A": "Le explica que no puede bajarla sin avisar y le sugiere hablar directamente con el chofer para ver si es un sobrante real.",
                    "B": "Revisa si realmente sobra una caja y, si el conteo del camión cierra igual, se la entrega para mantener buena relación.",
                    "C": "Rechaza los $10, pero le deja la caja fiada anotando el dato para que el vendedor se la facture mañana.",
                    "D": "Rechaza el ofrecimiento de inmediato, explica que toda carga está auditada bajo guía y reporta el hecho al chofer y administración."
                }
            },
            11: {
                "enunciado": "Debe trasladar varios sacos de 25 kg desde el camión hasta el depósito interno de un cliente ubicado a 30 metros:",
                "opciones": {
                    "A": "Carga dos sacos juntos al hombro en cada viaje para terminar en la mitad de tiempo y desocupar la calle rápido.",
                    "B": "Arrastra los sacos sobre un cartón grueso por el piso para evitar levantar peso constante con la espalda.",
                    "C": "Flexiona rodillas con espalda recta, pega la carga al cuerpo y utiliza carretilla para el traslado seguro.",
                    "D": "Pide al personal del cliente que le ayuden a cargar desde la puerta del camión para repartir el esfuerzo físico."
                }
            },
            12: {
                "enunciado": "Debe estibar en el furgón productos pesados (sacos de granos) junto a productos frágiles (galletas y pastas):",
                "opciones": {
                    "A": "Estiba por orden de entrega en ruta sin importar el peso, para no tener que mover cajas al llegar a cada cliente.",
                    "B": "Ubica los productos pesados en la base de forma trabada y los frágiles en niveles superiores evitando aplastamientos.",
                    "C": "Coloca los frágiles a un lado del furgón y los pesados al otro lado aunque el peso quede desbalanceado en un eje.",
                    "D": "Apila las cajas de galletas debajo solo si vienen en cartón reforzado para aprovechar el espacio alto."
                }
            },
            13: {
                "enunciado": "Al bajar una caja de salsa de tomate en la entrada de un comercio, tropieza con un escalón y se rompen varios frascos:",
                "opciones": {
                    "A": "Asume el incidente con honestidad, limpia el área con apoyo del chofer, resguarda el daño para registro y notifica al supervisor.",
                    "B": "Recoge los vidrios grandes, pide disculpas y le ofrece al comerciante pagarle los frascos rotos de su bolsillo para no reportar.",
                    "C": "Avisa al chofer que los frascos ya venían rotos desde el almacén para que los pasen como avería de transporte.",
                    "D": "Repone los frascos rotos tomando unidades de la caja de otro cliente y luego pide a almacén ajustar la diferencia."
                }
            },
            14: {
                "enunciado": "En su relación laboral con choferes de despacho y jefes de almacén en empleos anteriores:",
                "opciones": {
                    "A": "He tenido diferencias sobre cómo acomodar una ruta, pero dialogué con respeto y acaté la directriz operativa final.",
                    "B": "Cuando un chofer no colabora bajando bultos, prefiero bajar mi ritmo para que el trabajo sea equitativo.",
                    "C": "Prefiero que me indiquen qué bajar y hacerlo a mi manera sin que el chofer supervise cada movimiento.",
                    "D": "En todas las empresas donde laboré tuve choferes y jefes absolutamente perfectos sin el menor desacuerdo."
                }
            },
            15: {
                "enunciado": "Al preparar un pedido en almacén nota una caja de leche abollada y con mancha de humedad en una esquina:",
                "opciones": {
                    "A": "Abre la caja para verificar si los envases internos están sanos y, si no gotean, la despacha con cinta reforzada.",
                    "B": "La deja a un lado en el mismo pasillo para que el supervisor la revise al final de la tarde y toma otra sana.",
                    "C": "Separa el bulto, lo lleva al área de no conformes/averías y lo reemplaza por una unidad en perfecto estado.",
                    "D": "La incluye en el pedido de un cliente mayorista que vende al detal y suele descartar las cajas exteriores."
                }
            },
            16: {
                "enunciado": "En medio de la ruta, el chofer se detiene y le pide ayuda para bajar 2 paletas de madera de la empresa para venderlas a un conocido:",
                "opciones": {
                    "A": "Le dice que prefiero no involucrarse y se queda esperando en la cabina mientras el chofer resuelve solo.",
                    "B": "Le recuerda que las paletas están inventariadas, pero si el chofer insiste en que son viejas, le ayuda para evitar roces.",
                    "C": "Le advierte que si las vende no cuenten con usted para encubrirlo, pero no reporta nada al regresar a planta.",
                    "D": "Se niega a participar, recuerda que son activos de la empresa y notifica el hecho a Logística y Seguridad."
                }
            },
            17: {
                "enunciado": "Al terminar de descargar una gandola quedan en el andén clavos oxidados, astillas de paleta y plástico elástico:",
                "opciones": {
                    "A": "Recoge maderas y clavos, barre el andén, deposita residuos en su contenedor y deja el área despejada y segura.",
                    "B": "Recoge únicamente los clavos y maderas grandes para evitar pinchazos y deja el barrido al personal de limpieza.",
                    "C": "Empuja los desperdicios hacia la esquina del andén para despejar el paso de las transpaletas y avisa a mantenimiento.",
                    "D": "Deja el área así si ya hay otro camión esperando para descargar y limpia todo junto al final del turno."
                }
            },
            18: {
                "enunciado": "En una parada el encargado recibe el pedido pero dice que no firmará ni sellará la factura porque el dueño salió:",
                "opciones": {
                    "A": "Le pide que anote al menos su nombre y teléfono en un papel aparte como respaldo y le deja la mercancía.",
                    "B": "Explica con respeto que sin firma y cédula legible no puede soltar carga, coordina con chofer y vendedor y resguarda el pedido.",
                    "C": "Descarga la mercancía si es un cliente habitual que siempre paga puntual y le pide al vendedor pasar por la firma luego.",
                    "D": "Espera media hora afuera a ver si el dueño regresa y, si no llega, deja el pedido para no devolver carga."
                }
            },
            19: {
                "enunciado": "Sobre la honestidad y el respeto por la mercancía que se abre o daña accidentalmente en el camión o almacén:",
                "opciones": {
                    "A": "Si un paquete de galletas se rompe por completo y va a merma, no veo problema en probar una unidad antes de botarlo.",
                    "B": "Jamás en toda mi vida he sentido la tentación de probar un producto ni tomar un centavo ajeno sin permiso.",
                    "C": "Resguardo cada producto con integridad, reportando cualquier merma formalmente pues pertenece a la empresa o al cliente.",
                    "D": "Aparto los envases rotos en la cabina para entregarlos al final de la semana junto con el resto de devoluciones."
                }
            },
            20: {
                "enunciado": "En el conteo físico diario del almacén detecta que faltan 4 fardos de arroz respecto al conteo de la mañana:",
                "opciones": {
                    "A": "Verifica primero si se despacharon en algún pedido urgente sin registrar antes de reportar el faltante al jefe.",
                    "B": "Anota el conteo real en la hoja y espera al inventario semanal para confirmar si fue un error de lectura matutina.",
                    "C": "Reporta la diferencia de inmediato al Jefe de Almacén, revisa órdenes despachadas y colabora en aclarar el saldo.",
                    "D": "Pregunta a sus compañeros de cuadrilla si alguien movió los fardos a otro pasillo y cierra el turno sin escalarlo."
                }
            },
            21: {
                "enunciado": "Debe embalar e identificar una paleta armada para despacho a primera hora del día siguiente:",
                "opciones": {
                    "A": "Da dos vueltas rápidas de plástico elástico en la parte superior y anota el nombre de la ruta con marcador en una caja.",
                    "B": "La deja bien apilada en la zona de despacho sin envolver para que el chofer pueda revisar las cajas antes de montar.",
                    "C": "Envuelve solo las filas centrales para ahorrar plástico y coloca una copia de la factura encima de la paleta.",
                    "D": "Envuelve firmemente con envoplast trabado a la base, coloca tarjeta legible de ruta y la ubica en zona de despacho."
                }
            },
            22: {
                "enunciado": "Al llegar a un cliente en calle empinada bajo lluvia fuerte, la rampa de descarga del camión está muy resbalosa:",
                "opciones": {
                    "A": "Baja las cajas lo más rápido posible corriendo a pasos cortos para mojarse lo menos posible y evitar dañar el cartón.",
                    "B": "Verifica cuñas en las ruedas, usa calzado antiresbalante, baja la carga con precaución y transita con paso firme.",
                    "C": "Propone al chofer esperar 20 minutos dentro de la cabina a que baje la lluvia aunque se atrase la ruta.",
                    "D": "Pasa las cajas en cadena desde el borde del camión hacia el local para evitar subir y bajar por la rampa."
                }
            },
            23: {
                "enunciado": "Al terminar la ruta de reparto en la tarde, corresponde revisar y limpiar el furgón del camión asignado:",
                "opciones": {
                    "A": "Barre la plataforma, recoge zunchos y papeles, limpia la cabina y reporta al chofer cualquier daño visible en carrocería.",
                    "B": "Recoge únicamente los cartones grandes y deja el barrido fino para cuando laven el camión el fin de semana.",
                    "C": "Limpia la batea de carga pero deja la cabina al chofer porque es el espacio donde él maneja todo el día.",
                    "D": "Pregunta al chofer si requiere ayuda con la limpieza y, si dice que no hace falta, se retira a marcar salida."
                }
            },
            24: {
                "enunciado": "Sobre el control emocional cuando un comerciante le habla de mala manera exigiendo que baje la carga más rápido:",
                "opciones": {
                    "A": "Le respondo con tono seco que estamos trabajando lo más rápido posible y que no hace falta levantar la voz.",
                    "B": "He enfrentado clientes impacientes en ruta, pero mantengo serenidad, educación y completo la entrega con agilidad.",
                    "C": "Poseo una paz interior inalterable; absolutamente ningún maltrato verbal ni discusión me ha molestado jamás.",
                    "D": "Dejo que el chofer atienda al cliente mientras yo me limito a bajar las cajas en silencio sin mirarlo."
                }
            },
            25: {
                "enunciado": "Un chofer le propone no bajar 2 bultos de un pedido grande asegurando que el mayorista nunca cuenta caja por caja:",
                "opciones": {
                    "A": "Le dice que usted sí va a bajar el pedido completo y evita volver a salir en ruta con ese chofer sin reportarlo.",
                    "B": "Baja el pedido completo fingiendo no haber escuchado la propuesta para no generar un conflicto en carretera.",
                    "C": "Le advierte al chofer que si el cliente reclama usted dirá la verdad, pero deja que él decida qué hacer.",
                    "D": "Rechaza la propuesta categóricamente, entrega el 100% de la factura y notifica el incidente a Gerencia de Operaciones."
                }
            },
            26: {
                "enunciado": "Al estibar en almacén nota que la paleta de madera disponible tiene dos tablas rajadas y un clavo sobresaliente:",
                "opciones": {
                    "A": "Dobla el clavo con una piedra o martillo y coloca cartón grueso sobre las tablas rajadas para poder usarla.",
                    "B": "Descarta la paleta rota, la retira al área de reparación y traslada la carga a una paleta en óptimas condiciones.",
                    "C": "La usa únicamente para cajas livianas de galletas donde el peso no terminará de partir las tablas.",
                    "D": "La aparta a un lado del pasillo sin señalizarla y busca otra paleta buena para no retrasar su pedido."
                }
            },
            27: {
                "enunciado": "Se convoca a la cuadrilla a un inventario general de fin de mes que se extenderá dos horas después del horario normal:",
                "opciones": {
                    "A": "Asiste la primera hora y pide permiso para retirarse si ya terminó de contar los pasillos asignados a su cargo.",
                    "B": "Asume la extensión con compromiso, realiza los conteos físicos con rigor y apoya hasta culminar el cuadre.",
                    "C": "Participa en el conteo pero sugiere dividir la tarea en dos días para evitar errores por cansancio nocturno.",
                    "D": "Se ofrece a apoyar únicamente en el orden de las cajas mientras los almacenistas antiguos llevan las hojas de conteo."
                }
            },
            28: {
                "enunciado": "Al descargar sacos de harina en la bodega de un cliente, nota que el piso donde le indican bajar está manchado con aceite:",
                "opciones": {
                    "A": "Coloca los sacos exactamente donde indicó el cliente para no contradecirlo, aclarando que el piso está sucio.",
                    "B": "Solicita con amabilidad cartones limpios o una paleta plástica para aislar el piso y asienta la carga en área seca.",
                    "C": "Baja los sacos en la entrada del negocio fuera de la bodega para que el personal del cliente los mueva después.",
                    "D": "Usa el cartón de retorno del camión sin pedir permiso al cliente para cubrir el aceite y descarga rápido."
                }
            },
            29: {
                "enunciado": "En su relación con otros ayudantes cuando felicitan o premian a un compañero por su rendimiento:",
                "opciones": {
                    "A": "Jamás en toda mi vida he sentido la mínima envidia, recelo ni molestia cuando felicitan a otro ayudante.",
                    "B": "A veces siento sana emulación o deseo de destacar, pero me enfoco en cargar con técnica, cuidar productos y ser puntual.",
                    "C": "Considero que a veces se premia más a quien hace ruido trabajando que a quien cuida mejor la mercancía.",
                    "D": "Me concentro estrictamente en mis tareas diarias sin prestar atención a los reconocimientos de otros."
                }
            },
            30: {
                "enunciado": "La Dirección le pide hacer un reconteo discreto en una ruta de despacho ante sospechas de faltantes continuos:",
                "opciones": {
                    "A": "Pide a la Dirección que mejor envíe a un auditor externo para no dañar su relación diaria con los choferes.",
                    "B": "Realiza el conteo general por paleta sin abrir cajas para no levantar sospechas en el chofer durante el viaje.",
                    "C": "Ejecuta la verificación física bulto a bulto con reserva y rigor contra guías, entregando el reporte privado a Dirección.",
                    "D": "Comenta al chofer que hay una revisión rutinaria de calidad para poder contar todo abiertamente sin incomodidad."
                }
            }
        }
    },

    # =========================================================================
    # 14. ASISTENCIA ADMINISTRATIVA CONTABLE (CJS-AAC) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "14_ASISTENCIA_ADMINISTRATIVA_CONTABLE": {
        "codigo": "CJS-AAC",
        "titulo": "EVALUACIÓN PSICOTÉCNICA SITUACIONAL EN ASISTENCIA ADMINISTRATIVA CONTABLE",
        "instrucciones": "Lea con atención cada situación laboral, contable y tributaria. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de actuar; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "El primer día hábil a las 8:00 a.m. debe ejecutar el cierre de mes en Cata Suite, pero faltan 3 facturas de ventas por sincronizar:",
                "opciones": {
                    "A": "Ejecuta el cierre puntual a las 8:00 a.m. y carga esas 3 facturas el día 1 del mes nuevo para no atrasar reportes.",
                    "B": "Pausa el cierre y espera hasta la tarde a que el departamento de ventas sincronice las facturas por su cuenta.",
                    "C": "Carga manualmente los montos de las 3 facturas en Excel para emitir el reporte y cierra el sistema sin ellas.",
                    "D": "Coordina sincronización prioritaria de las 3 facturas, ejecuta el cierre formal y resguarda los reportes en PDF."
                }
            },
            2: {
                "enunciado": "Al certificar el Libro de Compras contra facturas físicas, detecta una factura con error en el número de control fiscal impreso:",
                "opciones": {
                    "A": "La incluye en el libro usando el número de factura como referencia temporal mientras el proveedor envía corrección.",
                    "B": "Retiene su inclusión fiscal, solicita refacturación o corrección formal al proveedor y la asienta ya saneada.",
                    "C": "La registra en el libro para no perder el crédito fiscal del mes y anexa una nota aclaratoria en la carpeta.",
                    "D": "La excluye definitivamente del libro de compras y la pasa como gasto no deducible sin contactar al proveedor."
                }
            },
            3: {
                "enunciado": "Al preparar retenciones de ISLR por honorarios de la quincena, nota que el sistema aplicó 1% en lugar del 3% legal:",
                "opciones": {
                    "A": "Ajusta el cálculo al 3% legal, emite el comprobante correcto, elabora la planilla y notifica a Administración.",
                    "B": "Declara el 1% que arrojó el sistema esta quincena y compensa el 2% restante en el próximo pago al profesional.",
                    "C": "Deja el comprobante al 1% si ya se emitió el pago bancario para no generar diferencias con Tesorería.",
                    "D": "Notifica al proveedor que debe devolver el 2% en efectivo antes de corregir la planilla ante el SENIAT."
                }
            },
            4: {
                "enunciado": "Respecto a su desempeño y rigor durante semanas con coincidencia de cierres mensuales y plazos fiscales:",
                "opciones": {
                    "A": "Cuando los plazos se juntan, priorizo declarar a tiempo aunque deba revisar el archivo físico la semana siguiente.",
                    "B": "He sentido tensión ante plazos fiscales y cierres simultáneos, pero mantengo concentración y precisión en los papeles.",
                    "C": "Jamás en toda mi vida profesional he sentido estrés ni dudas al clasificar una cuenta de gastos.",
                    "D": "Prefiero delegar el archivo físico de facturas en otros asistentes para concentrarme solo en el sistema."
                }
            },
            5: {
                "enunciado": "Al preparar la declaración municipal (SAMAT), los ingresos brutos del Libro de Ventas difieren de los reflejados en Cata Suite:",
                "opciones": {
                    "A": "Declara el monto del Libro de Ventas por ser el documento fiscal timbrado y revisa la diferencia en Cata Suite después.",
                    "B": "Declara el monto mayor entre ambos reportes por precaución para evitar multas por subdeclaración ante la Alcaldía.",
                    "C": "Pide autorización a Gerencia para declarar un monto provisional y luego presentar una declaración sustitutiva.",
                    "D": "Concilia facturación, notas de crédito y libro de ventas, ubica la causa raíz y declara ingresos brutos certificados."
                }
            },
            6: {
                "enunciado": "El primer día del mes debe conciliar bancos, pero la agencia bancaria aún no entrega los estados de cuenta sellados en físico:",
                "opciones": {
                    "A": "Espera a tener los estados de cuenta físicos sellados para iniciar la conciliación y evitar doble revisión.",
                    "B": "Concilia definitivamente con la captura de pantalla del portal web y archiva esa impresión como soporte final.",
                    "C": "Descarga extractos digitales para avanzar el cruce y gestiona formalmente los estados sellados para el legajo final.",
                    "D": "Solicita a Gerencia cambiar de banco si la agencia no entrega los estados sellados el primer día hábil."
                }
            },
            7: {
                "enunciado": "Debe elaborar los papeles de trabajo de provisiones del mes (obsolescencia de inventario, incobrables y gastos fijos):",
                "opciones": {
                    "A": "Sustenta cada estimación con reportes analíticos de Cata Suite, calcula según políticas contables y anexa soportes.",
                    "B": "Repite el porcentaje de provisión del mes anterior ajustado por inflación para agilizar el cierre contable.",
                    "C": "Calcula únicamente los gastos fijos conocidos y deja obsolescencia e incobrables para el cierre anual.",
                    "D": "Solicita a Almacén y Cobranzas que estimen ellos sus montos y los carga directamente sin cruzar con sistema."
                }
            },
            8: {
                "enunciado": "Son las 5:45 p.m. (sale a las 6:00 p.m.) del día 8 del mes, plazo límite interno para imprimir y encuadernar libros contables:",
                "opciones": {
                    "A": "Asume la extensión horaria, culmina la impresión y verificación correlativa de los libros y los resguarda según manual.",
                    "B": "Deja los archivos listos en PDF a las 6:00 p.m. y realiza la impresión física a primera hora del día 9.",
                    "C": "Imprime solo el Libro Diario y el Mayor hoy y deja el Libro de Inventario para la semana entrante.",
                    "D": "Pide al contador externo autorización para mantener los libros en formato digital hasta el cierre trimestral."
                }
            },
            9: {
                "enunciado": "Sobre la exactitud en el registro de números de control fiscal, fechas y orden cronológico en archivadores:",
                "opciones": {
                    "A": "Jamás en ninguno de mis empleos anteriores he cometido un error de digitación en una factura o planilla fiscal.",
                    "B": "Si el error de digitación es solo en el número de control y no afecta el monto del IVA, lo corrijo el mes siguiente.",
                    "C": "Al detectar una inconsistencia involuntaria en una fecha o correlativo, documento la corrección formal en libros.",
                    "D": "Confío en la validación automática del sistema administrativo y solo reviso manualmente las facturas de montos altos."
                }
            },
            10: {
                "enunciado": "Un directivo le pide retirar una factura original de gasto de una carpeta contable ya cerrada para un trámite externo:",
                "opciones": {
                    "A": "Se la entrega dejando una fotocopia simple dentro de la carpeta con una nota adhesiva indicando quién la tiene.",
                    "B": "Le pide firmar un vale de préstamo de documento original con compromiso de devolverla en 48 horas.",
                    "C": "Le consulta al contador externo por teléfono si puede prestar el original por tratarse de un directivo.",
                    "D": "Explica con respeto que los originales archivados son inamovibles por auditoría y entrega una copia certificada sellada."
                }
            },
            11: {
                "enunciado": "Al revisar Notas de Crédito del mes para el Libro de Ventas, dos de ellas no tienen anexada la copia de la factura de origen:",
                "opciones": {
                    "A": "Las incluye en el libro si el número de factura de origen aparece escrito en el cuerpo de la Nota de Crédito.",
                    "B": "Deja esas dos Notas de Crédito fuera del libro este mes hasta que Facturación entregue las copias físicas.",
                    "C": "Solicita a Facturación las copias de las facturas originales, valida coincidencia de base e IVA y completa el legajo.",
                    "D": "Imprime una captura de pantalla de la factura desde el sistema para anexarla en lugar de la copia formal."
                }
            },
            12: {
                "enunciado": "Debe entregar el informe periódico de actividades contables del mes a la Gerencia Administrativa:",
                "opciones": {
                    "A": "Envía las planillas de declaración pagadas en PDF adjuntas en un correo breve confirmando cumplimiento.",
                    "B": "Consolida estado del cierre en Cata Suite, resumen de retenciones (ISLR/SAMAT), conciliaciones y libros impresos.",
                    "C": "Reporta únicamente los pendientes o problemas encontrados en el mes asumiendo que lo cerrado no requiere detalle.",
                    "D": "Entrega el balance de comprobación impreso del sistema para que la Gerencia revise las cuentas directamente."
                }
            },
            13: {
                "enunciado": "Al auditar facturas de compras detecta que un proveedor incluyó gastos personales ajenos a la actividad de la empresa:",
                "opciones": {
                    "A": "Separa la factura, notifica a Administración la no deducibilidad y evita cargarla al crédito fiscal del Libro de Compras.",
                    "B": "La registra en el Libro de Compras como gasto general para no descuadrar el pago bancario ya realizado.",
                    "C": "La carga únicamente en contabilidad interna como gasto no deducible sin avisar a Administración para evitar roces.",
                    "D": "Solicita al proveedor que cambie la descripción en una nueva factura para poder aprovechar el crédito fiscal."
                }
            },
            14: {
                "enunciado": "En su relación con gerentes administrativos y contadores externos en empleos anteriores:",
                "opciones": {
                    "A": "He tenido discrepancias técnicas sobre provisiones con auditores, resolviéndolas con normas contables y respeto.",
                    "B": "Prefiero aplicar exactamente el criterio del contador externo sin cuestionar para evitar demoras en el cierre.",
                    "C": "A veces las gerencias piden reportes rápidos sin valorar el rigor contable, por lo que mantengo mis tiempos fijos.",
                    "D": "En todas las empresas donde laboré tuve gerentes administrativos absolutamente perfectos y libres de fallas."
                }
            },
            15: {
                "enunciado": "Al imprimir los reportes de cierre de Cata Suite (inventario y cuentas por cobrar), la impresora se queda sin tóner a mitad:",
                "opciones": {
                    "A": "Guarda todo en PDF y decide no imprimir ese mes dado que el respaldo digital ya garantiza la información.",
                    "B": "Resguarda los archivos en PDF seguro, gestiona reposición de tóner con suministros y culmina la impresión física.",
                    "C": "Imprime lo que falta en modo borrador claro para completar la carpeta el mismo día aunque salga poco legible.",
                    "D": "Pide permiso para enviar los archivos por correo personal e imprimirlos en una papelería cercana a la oficina."
                }
            },
            16: {
                "enunciado": "Un compañero le pide discretamente ver las planillas de retención de ISLR para comparar honorarios y sueldos del área:",
                "opciones": {
                    "A": "Le comenta únicamente rangos generales sin mostrar nombres ni documentos para no violar la confidencialidad.",
                    "B": "Le dice que solicite esa información a Talento Humano ya que usted solo archiva los comprobantes fiscales.",
                    "C": "Le muestra su propia retención y le aclara que no puede enseñarle la de otros colaboradores.",
                    "D": "Rechaza la solicitud con firmeza recordando que la información tributaria y salarial está bajo estricta reserva."
                }
            },
            17: {
                "enunciado": "En el Libro de Ventas nota que una factura de hace dos meses fue anulada en el software, pero nunca se emitió Nota de Crédito fiscal:",
                "opciones": {
                    "A": "Tramita la regularización emitiendo la Nota de Crédito fiscal conforme a providencia y aplica el ajuste en el período.",
                    "B": "Reabre el Libro de Ventas de hace dos meses para eliminar la factura y evitar declarar una Nota de Crédito tardía.",
                    "C": "Deja la factura como válida en el libro histórico para no generar diferencias ante una posible fiscalización.",
                    "D": "Consulta con Facturación si pueden anular el físico original aunque ya hayan pasado dos cierres mensuales."
                }
            },
            18: {
                "enunciado": "Falla el servidor de Cata Suite justo el día que vence el plazo de declaración y pago del impuesto municipal (SAMAT):",
                "opciones": {
                    "A": "Espera hasta el final del día a que Sistemas recupere el servidor y, si no vuelve, presenta la declaración mañana.",
                    "B": "Usa papeles de trabajo preliminares y reportes respaldados en PDF, concilia bases y gestiona el pago oportuno.",
                    "C": "Declara exactamente el mismo monto del mes pasado para cumplir la fecha y luego tramita una sustitutiva.",
                    "D": "Notifica a la Gerencia que la falla es de Sistemas para dejar constancia de que el retraso no es responsabilidad suya."
                }
            },
            19: {
                "enunciado": "Sobre la honradez y el resguardo de cheques, comprobantes o efectivo que transitan por el área contable:",
                "opciones": {
                    "A": "Guardo los cheques recibidos en mi gaveta estándar sin llave durante el día para tenerlos a mano al registrar.",
                    "B": "Jamás en toda mi vida he sentido la mínima curiosidad por mirar un extracto ajeno ni tocar dinero ajeno.",
                    "C": "Custodio con integridad y pulcritud valores, comprobantes y fondos asignados, reportando cualquier anomalía.",
                    "D": "Si encuentro un cheque sin dueño claro sobre un escritorio, lo dejo allí mismo para que el responsable lo ubique."
                }
            },
            20: {
                "enunciado": "Al preparar el archivo definitivo del mes observa que las carpetas de compras están desordenadas y sin secuencia cronológica:",
                "opciones": {
                    "A": "Las archiva tal como las recibió de Compras para no perder tiempo y las ordena únicamente si llega una auditoría.",
                    "B": "Separa únicamente las facturas de montos grandes en orden cronológico y agrupa las pequeñas al final de la carpeta.",
                    "C": "Organiza en estricto orden cronológico por fecha, anexa comprobantes de IVA e ISLR y rotula según manual.",
                    "D": "Devuelve las carpetas al analista de compras exigiendo que las entregue ordenadas antes de recibirlas."
                }
            },
            21: {
                "enunciado": "Al calcular la provisión por obsolescencia en Cata Suite, aparecen productos vencidos que aún no se han dado de baja física:",
                "opciones": {
                    "A": "Excluye esos productos de la provisión hasta que Almacén entregue el acta firmada de destrucción física.",
                    "B": "Da de baja contable el inventario de inmediato sin esperar el acta física para reflejar la pérdida real.",
                    "C": "Mantiene el valor normal del inventario en libros para no afectar la rentabilidad del mes mientras Almacén decide.",
                    "D": "Refleja la provisión real soportada en el reporte del sistema y alerta a Administración y Almacén para disposición formal."
                }
            },
            22: {
                "enunciado": "El contador externo señala una diferencia de $50 entre la conciliación bancaria y el balance general en Cata Suite:",
                "opciones": {
                    "A": "Propone al contador ajustar los $50 contra gastos bancarios menores para no retrasar la emisión del balance.",
                    "B": "Revisa transacción por transacción (cheques, comisiones, partidas en tránsito) hasta ubicar el origen y documenta el ajuste.",
                    "C": "Solicita al analista de conciliación que resuelva la diferencia de $50 por ser el responsable directo de bancos.",
                    "D": "Deja los $50 como partida en tránsito por aclarar este mes y programa su revisión para la próxima semana."
                }
            },
            23: {
                "enunciado": "Varios comprobantes de retención de ISLR enviados por clientes especiales tienen RIF equivocado o montos que no cuadran:",
                "opciones": {
                    "A": "Gestiona de inmediato ante los clientes la emisión corregida para proteger el crédito fiscal deducible de la empresa.",
                    "B": "Aplica el descuento en las cuentas por cobrar del cliente y registra las retenciones erradas como gasto operativo.",
                    "C": "Declara los montos reales que corresponden en el portal aunque el comprobante físico del cliente diga otra cifra.",
                    "D": "Archiva los comprobantes errados y pide a Ventas que le recuerden al cliente emitirlos bien el mes entrante."
                }
            },
            24: {
                "enunciado": "Sobre su autocontrol emocional ante cierres congestionados y requerimientos urgentes de última hora:",
                "opciones": {
                    "A": "Pido que no me interrumpan con consultas menores durante los días de cierre para evitar errores de cálculo.",
                    "B": "He tenido jornadas de alta presión por cierres e impuestos, pero organizo prioridades con método y rigor.",
                    "C": "Poseo una templanza inalterable; ningún descuadre numérico ni exigencia de auditoría me ha molestado jamás.",
                    "D": "Suelo trabajar más rápido en esos días aunque deba repasar los archivos físicos una vez pasado el cierre."
                }
            },
            25: {
                "enunciado": "Un proveedor pide que le paguen su factura sin aplicar la retención de ISLR legal, ofreciendo firmar una carta asumiendo el riesgo:",
                "opciones": {
                    "A": "Consulta con la Gerencia Administrativa si aceptan la carta de exoneración del proveedor por tratarse de un aliado clave.",
                    "B": "Le paga el monto bruto si el proveedor demuestra que ya declaró sus impuestos estimados del ejercicio.",
                    "C": "Aplica una retención menor acordada con el proveedor para reducir el impacto en su flujo de caja.",
                    "D": "Rechaza la solicitud, explica la obligación legal como agente de retención y aplica la deducción con su comprobante."
                }
            },
            26: {
                "enunciado": "Al imprimir los libros contables obligatorios del mes nota que el analista anterior dejó sin imprimir los de hace dos meses:",
                "opciones": {
                    "A": "Imprime únicamente los del mes vigente para cumplir su propia gestión y notifica por correo el atraso anterior.",
                    "B": "Audita que los cierres rezagados estén saneados, imprime en orden cronológico correlativo y completa el mes vigente.",
                    "C": "Imprime el mes actual dejando folios en blanco estimados para rellenar después los meses atrasados.",
                    "D": "Solicita autorización para reiniciar la foliatura desde el mes actual y archivar los anteriores solo en PDF."
                }
            },
            27: {
                "enunciado": "Se requiere extender la jornada 45 minutos para transmitir la declaración del SAMAT antes del cierre del portal a las 7:00 p.m.:",
                "opciones": {
                    "A": "Deja los datos cargados en borrador a las 6:00 p.m. para que la administradora solo presione enviar desde su casa.",
                    "B": "Asume la extensión con compromiso, culmina la transmisión, descarga certificado y comprobante, y cierra el legajo.",
                    "C": "Se retira a su hora habitual y se conecta desde su teléfono en casa para intentar transmitir antes de las 7:00 p.m.",
                    "D": "Transmite una declaración estimada a las 5:50 p.m. para salir puntual y corrige mañana con una sustitutiva."
                }
            },
            28: {
                "enunciado": "Al archivar los soportes fiscales del mes nota que el archivador metálico está en un pasillo común y su cerradura está dañada:",
                "opciones": {
                    "A": "Traslada los legajos originales a un área segura bajo llave y reporta la anomalía para el cambio inmediato de cerradura.",
                    "B": "Deja las carpetas en ese archivador por hoy y envía un correo a Mantenimiento solicitando reparar la llave.",
                    "C": "Guarda únicamente las carpetas de nómina y bancos en su escritorio y deja las de compras en el pasillo.",
                    "D": "Coloca un letrero de 'Solo personal autorizado' en el archivador mientras llega el repuesto de la cerradura."
                }
            },
            29: {
                "enunciado": "En su relación con otros profesionales del área administrativa cuando alguien recibe un reconocimiento:",
                "opciones": {
                    "A": "Jamás en toda mi vida profesional he sentido la mínima envidia, molestia ni recelo ante logros de otros colegas.",
                    "B": "A veces siento sana emulación o deseo de crecer, enfocándome en que mis cierres y libros fiscales sean impecables.",
                    "C": "Considero que el trabajo contable de archivo y tributos suele valorarse menos que las áreas comerciales.",
                    "D": "Me concentro estrictamente en mis entregables sin comparar mi avance profesional con el de mis compañeros."
                }
            },
            30: {
                "enunciado": "Presidencia le pide revisar en reserva los soportes de gastos de representación de los últimos tres meses de una gerencia:",
                "opciones": {
                    "A": "Pide al asistente de esa gerencia que le facilite las carpetas de gastos para agilizar la revisión sin dar detalles.",
                    "B": "Revisa únicamente las facturas mayores a $500 para entregar un panorama rápido a Presidencia.",
                    "C": "Ejecuta la revisión con sigilo: coteja originales vs. Cata Suite, valida requisitos fiscales y reporta solo a Presidencia.",
                    "D": "Sugiere a Presidencia que el contador externo realice la revisión para mantener total neutralidad interna."
                }
            }
        }
    },

    # =========================================================================
    # 15. CONTADOR (CJS-CPUB) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "15_CONTADOR": {
        "codigo": "CJS-CPUB",
        "titulo": "EVALUACIÓN PSICOTÉCNICA SITUACIONAL EN CONTADURÍA PÚBLICA Y GESTIÓN FISCAL",
        "instrucciones": "Lea detenidamente cada situación financiera, técnica y legal. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de actuar; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "Al preparar el cierre de ejercicio, Dirección sugiere diferir facturas de gastos reales al año siguiente para mejorar utilidades ante un banco:",
                "opciones": {
                    "A": "Propone diferir solo los gastos cuya factura física llegó después del cierre, dejando los demás en el período actual.",
                    "B": "Acepta el ajuste únicamente si la Dirección firma una carta de representación asumiendo la responsabilidad del criterio.",
                    "C": "Reclasifica parte de los gastos operativos como inversiones diferidas para mejorar el resultado sin omitir facturas.",
                    "D": "Rechaza la propuesta con base en el principio de devengo y fe pública, presentando estados financieros fidedignos."
                }
            },
            2: {
                "enunciado": "Al clasificar documentos del mes detecta cheques anulados a proveedores que no tienen reverso ni chequeo histórico en cuentas por pagar:",
                "opciones": {
                    "A": "Archiva los cheques anulados en una carpeta aparte y espera a que el proveedor reclame para verificar el saldo.",
                    "B": "Examina los documentos, recapitula el histórico de cada proveedor, ejecuta el reverso contable y actualiza pasivos.",
                    "C": "Reversa únicamente los cheques emitidos en el trimestre actual y deja los más antiguos para el cierre anual.",
                    "D": "Solicita a Tesorería emitir un reporte de cheques anulados antes de tocar cualquier cuenta en el libro mayor."
                }
            },
            3: {
                "enunciado": "Al cotejar la nómina contra asientos contables detecta un descuadre en retenciones de ISLR y deducciones parafiscales:",
                "opciones": {
                    "A": "Ajusta de inmediato los asientos de diario, concilia con Talento Humano y garantiza coincidencia con el libro mayor.",
                    "B": "Declara ante los entes los montos exactos de la nómina pagada y ajusta la diferencia en contabilidad el mes siguiente.",
                    "C": "Envia la diferencia a Talento Humano y pausa la contabilización de la nómina hasta que ellos corrijan su hoja.",
                    "D": "Aplica la diferencia menor contra gastos administrativos para cerrar el mes sin alterar los recibos ya pagados."
                }
            },
            4: {
                "enunciado": "Respecto a su desempeño y rigor técnico bajo la presión de cierres fiscales y auditorías externas:",
                "opciones": {
                    "A": "En semanas de cierre priorizo cumplir las declaraciones tributarias y dejo el análisis gerencial para después.",
                    "B": "He sentido tensión y fatiga mental ante plazos perentorios, pero mantengo serenidad, concentración y rigor técnico.",
                    "C": "Jamás en toda mi vida profesional he sentido fatiga, duda ni preocupación ante un cierre o auditoría externa.",
                    "D": "Prefiero delegar la revisión de auxiliares en los asistentes para enfocarme exclusivamente en los estados financieros."
                }
            },
            5: {
                "enunciado": "En una auditoría interna de tesorería nota que los ingresos bancarios de caja no coinciden con los comprobantes de ingreso procesados:",
                "opciones": {
                    "A": "Solicita a la cajera que revise sus recibos de la semana y entregue una explicación escrita antes de auditar bancos.",
                    "B": "Registra la diferencia temporalmente en una cuenta por aclarar para no frenar el balance mensual.",
                    "C": "Permite que Tesorería ajuste las diferencias menores con el fondo de caja chica mientras se revisa el procedimiento.",
                    "D": "Audita boletas de depósito, recibos y registros contables, aísla la inconsistencia y presenta informe a Gerencia."
                }
            },
            6: {
                "enunciado": "En contabilidad de costos observa que los costos indirectos no se asignan bajo una base técnica, distorsionando márgenes:",
                "opciones": {
                    "A": "Aplica un porcentaje fijo lineal de costos indirectos a todos los productos para simplificar la lectura comercial.",
                    "B": "Deja los costos indirectos agrupados como gasto general del período sin distribuirlos por línea de producto.",
                    "C": "Diseña estructura técnica de costos, codifica cuentas según lineamientos y genera cuadros analíticos para precios.",
                    "D": "Delega la estimación de márgenes al área comercial mientras Contabilidad lleva únicamente el costo directo de compra."
                }
            },
            7: {
                "enunciado": "Al contrastar cuentas contables contra Presupuesto detecta gastos fijos imputados erróneamente en cuentas de inversión de capital:",
                "opciones": {
                    "A": "Corrige mediante comprobante de ajuste, reclasifica según el catálogo oficial y homologa códigos con Presupuesto.",
                    "B": "Corrige el criterio a partir del próximo mes sin tocar los meses ya cerrados para no alterar comparativos.",
                    "C": "Mantiene la clasificación actual si el monto no altera el resultado neto de impuestos del ejercicio.",
                    "D": "Envía el hallazgo a Presupuesto para que sean ellos quienes ajusten sus reportes de ejecución a la contabilidad."
                }
            },
            8: {
                "enunciado": "Son las 4:50 p.m. (sale a las 5:00 p.m.) del día límite para enterar retenciones en el portal tributario y la página está lenta:",
                "opciones": {
                    "A": "Asume la extensión horaria, persiste hasta completar el formulario, descarga el certificado y actualiza la cartelera.",
                    "B": "Toma captura de pantalla de la lentitud del portal como respaldo de fuerza mayor y reintenta mañana a primera hora.",
                    "C": "Delega el intento nocturno en el asistente contable con su usuario para poder retirarse a su hora habitual.",
                    "D": "Se retira a las 5:00 p.m. y se conecta desde su hogar más tarde para intentar cargar la declaración."
                }
            },
            9: {
                "enunciado": "Sobre la exactitud en la codificación de asientos contables y elaboración de comprobantes de diario:",
                "opciones": {
                    "A": "Jamás en ninguno de mis empleos anteriores he tenido que corregir un asiento ni cometido un error de digitación.",
                    "B": "Si un asiento quedó en una subcuenta similar del mismo grupo de gastos, lo dejo así para no generar notas de ajuste.",
                    "C": "Al detectar una desviación en un registro procesado, aplico la corrección formal documentada mediante nota de ajuste.",
                    "D": "Reviso detalladamente los asientos mayores y confío en la parametrización automática del sistema para los menores."
                }
            },
            10: {
                "enunciado": "Un directivo le pide firmar una certificación de ingresos inflada para una empresa relacionada con el fin de tramitar una fianza:",
                "opciones": {
                    "A": "Propone emitir la certificación basándose en proyecciones futuras de ingresos en lugar de cifras históricas auditadas.",
                    "B": "Le sugiere al directivo que solicite la firma a un contador externo independiente para no comprometer su cargo interno.",
                    "C": "Firma el documento añadiendo una nota pequeña indicando que las cifras fueron suministradas por la gerencia sin auditar.",
                    "D": "Niega la solicitud recordando que su firma compromete su responsabilidad legal y ética, exigiendo soportes auditables."
                }
            },
            11: {
                "enunciado": "Al preparar la declaración de actividades económicas municipales, los ingresos del Libro de Ventas difieren de los estados bancarios:",
                "opciones": {
                    "A": "Declara el total de depósitos bancarios por precaución para evitar reparos fiscales en una inspección municipal.",
                    "B": "Declara el Libro de Ventas tal como está y guarda las diferencias bancarias sin conciliar en una carpeta aparte.",
                    "C": "Concilia ingresos de caja y banco vs. ventas reales, deduce notas de crédito sustentadas y declara base exacta.",
                    "D": "Solicita una prórroga informal ante la Alcaldía mientras termina de revisar los depósitos del mes."
                }
            },
            12: {
                "enunciado": "Detecta que una compra a crédito por $10.000 fue cargada por error directo a capital sin pasar por Cuentas por Pagar:",
                "opciones": {
                    "A": "Realiza el ajuste únicamente al cierre anual para no modificar los balances mensuales ya entregados a Dirección.",
                    "B": "Elabora el asiento de corrección en el programa contable, restaura el pasivo y archiva el soporte técnico en el legajo.",
                    "C": "Anula el comprobante original y vuelve a cargarlo con fecha del mes en curso sin dejar nota de ajuste.",
                    "D": "Notifica a Cuentas por Pagar para que lleven esa factura en Excel aparte mientras se corrige en el próximo ejercicio."
                }
            },
            13: {
                "enunciado": "Presidencia solicita proyecciones y análisis financiero para evaluar la viabilidad de invertir en una nueva flota de camiones:",
                "opciones": {
                    "A": "Prepara estados proforma, analiza flujos de caja, liquidez, rentabilidad y endeudamiento, y entrega recomendación técnica.",
                    "B": "Entrega el balance general actual y el saldo de bancos para que Presidencia decida si cuenta con capital propio.",
                    "C": "Calcula únicamente el costo de las cuotas mensuales del financiamiento frente al promedio de ventas actual.",
                    "D": "Recomienda postergar la inversión por principio de prudencia contable sin modelar escenarios de retorno."
                }
            },
            14: {
                "enunciado": "En su relación con auditores externos y fiscales tributarios respecto a criterios técnicos en empleos previos:",
                "opciones": {
                    "A": "He sostenido debates técnicos sobre providencias tributarias defendiendo la posición institucional con base legal y respeto.",
                    "B": "Prefiero aceptar de inmediato las observaciones de los fiscales para cerrar la inspección rápido sin generar fricciones.",
                    "C": "Evito confrontar criterios con auditores externos y dejo que sea la Dirección General quien negocie los ajustes.",
                    "D": "En todas las empresas donde laboré tuve auditores y directores perfectos que jamás discreparon con mis balances."
                }
            },
            15: {
                "enunciado": "Respecto al mantenimiento y actualización de la cartelera de información tributaria exigida por los entes reguladores:",
                "opciones": {
                    "A": "Actualiza la cartelera únicamente una vez al año después de la declaración definitiva de ISLR.",
                    "B": "Delega la actualización de la cartelera en el recepcionista y revisa solo cuando anuncian operativos fiscales.",
                    "C": "Mantiene exhibidos RIF vigente, última declaración ISLR, patente, solvencias y certificados al día evitando sanciones.",
                    "D": "Mantiene todos los documentos originales guardados en una carpeta en su oficina para mostrarlos si llega un fiscal."
                }
            },
            16: {
                "enunciado": "En cierre mensual observa facturas en Cuentas por Pagar con más de 180 días de antigüedad sin reclamo del proveedor:",
                "opciones": {
                    "A": "Las mantiene indefinidamente en pasivos para no alterar el balance ni despertar cobros antiguos.",
                    "B": "Las reclasifica directamente como otros ingresos al superar 180 días para limpiar el módulo de pasivos.",
                    "C": "Las traslada a una cuenta de pasivos contingentes sin investigar si fueron pagadas por otro banco.",
                    "D": "Audita cada caso, valida retenciones o pagos no cruzados, contacta a Compras y presenta informe para depuración."
                }
            },
            17: {
                "enunciado": "Al clasificar comprobantes de egreso nota que varios carecen de la firma de autorización del gerente responsable:",
                "opciones": {
                    "A": "Retiene el procesamiento contable, solicita la firma y justificación autorizada según manual y resguarda control interno.",
                    "B": "Contabiliza los comprobantes si el pago bancario ya se efectuó y pide la firma regularizadora a fin de mes.",
                    "C": "Los procesa en cuentas transitorias por aprobar para que no falten en la conciliación bancaria diaria.",
                    "D": "Devuelve el lote completo a Tesorería sin detallar cuáles comprobantes faltan por firma."
                }
            },
            18: {
                "enunciado": "Se promulga una reforma importante de ley tributaria y normas contables que entra en vigencia el próximo mes:",
                "opciones": {
                    "A": "Espera a que el proveedor del software contable libere la actualización automática para adaptar los procesos.",
                    "B": "Estudia el nuevo marco legal, adapta plan de cuentas y sistemas, capacita al equipo y asegura transición sin contingencias.",
                    "C": "Aplica los cambios gradualmente durante el trimestre mientras observa cómo los interpretan otras empresas del sector.",
                    "D": "Solicita contratar un asesor tributario externo para que se encargue de implementar la reforma en la empresa."
                }
            },
            19: {
                "enunciado": "Sobre la confidencialidad de utilidades netas, patrimonio y estados financieros de la compañía:",
                "opciones": {
                    "A": "Comento los resultados generales de rentabilidad con los gerentes operativos para que cuiden mejor los gastos.",
                    "B": "Jamás en toda mi vida profesional he sentido la mínima curiosidad por mirar un estado de cuenta ajeno.",
                    "C": "Custodio la información contable y societaria bajo estricto secreto profesional conforme a la ley de contaduría.",
                    "D": "Llevo copias de los estados financieros en mi laptop personal para poder avanzar análisis fuera de horario."
                }
            },
            20: {
                "enunciado": "Al auditar Cuentas por Cobrar detecta facturas de un cliente corporativo ya pagadas en banco que siguen abiertas en contabilidad:",
                "opciones": {
                    "A": "Notifica a Cobranzas y espera a que ellos apliquen los pagos en su módulo antes de tocar los libros contables.",
                    "B": "Realiza un ajuste global al saldo del cliente al cierre del mes sin detallar factura por factura.",
                    "C": "Cruza transferencias confirmadas contra saldos, aplica los pagos en sistema y emite antigüedad de saldos saneada.",
                    "D": "Deja las facturas abiertas hasta que el cliente envíe formalmente sus comprobantes de retención pendientes."
                }
            },
            21: {
                "enunciado": "Al cierre de mes el sistema contable se satura y pierde la sincronización de los asientos automáticos de ventas y compras:",
                "opciones": {
                    "A": "Valida integridad de la base de datos, coteja diario contra documentos físicos, reingresa partidas y asegura cuadre.",
                    "B": "Pospone el cierre contable hasta que Sistemas restaure una copia de seguridad y vuelva a correr los enlaces.",
                    "C": "Carga un asiento resumen manual con los totales del mes para emitir el balance rápido y luego detalla.",
                    "D": "Entrega el balance preliminar aclarando que faltan los asientos automáticos por falla informática."
                }
            },
            22: {
                "enunciado": "Se presenta una fiscalización presencial del SENIAT solicitando libros timbrados, retenciones y estados financieros:",
                "opciones": {
                    "A": "Solicita el plazo legal máximo para consignar los recaudos en la sede del SENIAT y ganar tiempo de revisión.",
                    "B": "Atiende con solvencia técnica, suministra libros, comprobantes y estados financieros solicitados, levantando acta formal.",
                    "C": "Delega la atención inicial en el asistente contable mientras usted valida los cierres de los últimos tres meses.",
                    "D": "Pide al fiscal esperar a que llegue el abogado tributario externo antes de mostrar cualquier libro contable."
                }
            },
            23: {
                "enunciado": "Al calcular el costo de ventas recibe un reporte de merma considerable de inventario sin acta de destrucción ni justificación:",
                "opciones": {
                    "A": "Contabiliza la merma directo al costo de ventas para reflejar la existencia física real sin demorar el cierre.",
                    "B": "Deja el valor del inventario intacto en libros hasta que Almacén consigne el acta de destrucción firmada.",
                    "C": "Solicita el acta técnica a Almacén/Calidad, cuantifica impacto en costos y evalúa su no deducibilidad fiscal según ley.",
                    "D": "Provisiona el 50% de la merma por prudencia contable mientras la Dirección investiga el faltante."
                }
            },
            24: {
                "enunciado": "Sobre el autocontrol emocional cuando un balance no cuadra por diferencias pequeñas cerca de la hora de entrega:",
                "opciones": {
                    "A": "Pido pausar la reunión de entrega una hora para revisar con calma sin sentir la presión del reloj.",
                    "B": "He enfrentado descuadres complejos bajo presión, pero mantengo paciencia analítica, método y calma hasta ubicar el origen.",
                    "C": "Poseo una serenidad inalterable; ningún descuadre numérico, inspección ni cierre me ha preocupado jamás.",
                    "D": "Trabajo acelerando el ritmo de revisión aunque el cansancio me lleve a repasar las mismas cuentas varias veces."
                }
            },
            25: {
                "enunciado": "Un socio minoritario le solicita estados financieros detallados y auxiliares para usarlos en un litigio contra la Junta Directiva:",
                "opciones": {
                    "A": "Le entrega únicamente el balance general anual ya publicado por considerar que tiene derecho como accionista.",
                    "B": "Le pide que envíe la solicitud por correo formal y le reenvía el correo a Presidencia para que ellos respondan.",
                    "C": "Le facilita una reunión verbal para explicarle cifras generales sin entregarle copias digitales ni impresas.",
                    "D": "Rechaza la entrega informal, orienta a canalizar por vía estatutaria formal y notifica a Presidencia y Legal."
                }
            },
            26: {
                "enunciado": "En la conciliación bancaria de cierre detecta una nota de débito no identificada por un monto relevante en la cuenta principal:",
                "opciones": {
                    "A": "La asienta temporalmente como gasto financiero para cerrar el balance y solicita aclaratoria al banco el lunes.",
                    "B": "Gestiona copia del soporte ante el ejecutivo bancario, asienta como no reconocida y formaliza reclamo de reintegro.",
                    "C": "La deja fuera de libros como partida en tránsito sin notificar a Gerencia hasta confirmar si fue error bancario.",
                    "D": "Consulta con Tesorería y, si nadie la recuerda, la reclasifica como comisión bancaria extraordinaria."
                }
            },
            27: {
                "enunciado": "Se requiere extender la jornada para concluir estados financieros auditados que se presentarán en asamblea de accionistas:",
                "opciones": {
                    "A": "Entrega los estados financieros básicos hoy y envía las notas explicativas al día siguiente antes de la asamblea.",
                    "B": "Asume la extensión con compromiso, culmina notas explicativas, audita balances y entrega el expediente listo.",
                    "C": "Propone adelantar el trabajo desde casa y enviarlo por correo en la madrugada para evitar salir tarde de oficina.",
                    "D": "Solicita postergar la asamblea 24 horas para garantizar una revisión descansada sin riesgo de errores."
                }
            },
            28: {
                "enunciado": "Al culminar el período fiscal, corresponde organizar el resguardo legal de comprobantes de diario, facturas y declaraciones:",
                "opciones": {
                    "A": "Garantiza archivo cronológico físico y digital, foliado, rotulado y custodiado bajo llave según plazos de prescripción.",
                    "B": "Digitaliza todos los soportes en la nube y descarta los físicos mayores a dos años para ahorrar espacio.",
                    "C": "Entrega las cajas selladas al depósito general de almacén dejando el resguardo a cargo del personal de planta.",
                    "D": "Archiva físicamente solo las declaraciones y libros oficiales, dejando facturas de gastos solo en digital."
                }
            },
            29: {
                "enunciado": "En su relación con otros profesionales de contabilidad y administración cuando alguien recibe reconocimientos:",
                "opciones": {
                    "A": "Jamás en toda mi vida profesional he sentido la mínima envidia, recelo ni inconformidad por logros de colegas.",
                    "B": "A veces siento sana emulación ante el éxito técnico ajeno, enfocándome en pulir mis análisis y calidad contable.",
                    "C": "Considero que el criterio técnico del contador suele valorarse menos que los resultados rápidos de ventas.",
                    "D": "Me concentro estrictamente en la exactitud de mis balances sin comparar mi reconocimiento con el de otros."
                }
            },
            30: {
                "enunciado": "Presidencia le encomienda auditar en reserva los estados financieros de una filial ante sospechas de manejo irregular de fondos:",
                "opciones": {
                    "A": "Avisa al contador de la filial que hará una revisión de rutina para facilitar el acceso rápido a los libros.",
                    "B": "Revisa únicamente los movimientos de bancos mayores a $5.000 para entregar un diagnóstico inicial rápido.",
                    "C": "Ejecuta la auditoría con sigilo: examina libros, bancos y registros, y entrega informe reservado a Presidencia.",
                    "D": "Sugiere a Presidencia contratar una firma auditora externa para evitar conflictos con colegas del mismo grupo."
                }
            }
        }
    },

    # =========================================================================
    # 16. COORDINACIÓN DE VENTAS (CJS-CSV) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "16_COORDINACION_DE_VENTAS": {
        "codigo": "CJS-CSV",
        "titulo": "EVALUACIÓN PSICOTÉCNICA EN COORDINACIÓN Y SUPERVISIÓN DE VENTAS",
        "instrucciones": "Lea con atención cada situación de estrategia comercial, liderazgo en calle y gestión de cobranza. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de actuar; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "Al cierre de mes nota que un asesor estrella concentró el 60% de su cuota en un solo mayorista con crédito no autorizado, descuidando el 40% de su ruta:",
                "opciones": {
                    "A": "Reconoce su volumen mensual pero le advierte en privado que el próximo mes debe mejorar su cobertura minorista.",
                    "B": "Le retira temporalmente ese cliente mayorista para asignarlo a cuentas clave y obligarlo a trabajar las bodegas.",
                    "C": "Mantiene el esquema actual mientras el mayorista pague puntual, priorizando asegurar el presupuesto mensual de la zona.",
                    "D": "Interviene la zona, audita la cartera, aplica el límite crediticio formal y reestructura el ruteo para recuperar cobertura."
                }
            },
            2: {
                "enunciado": "En acompañamiento de campo observa que un vendedor nuevo titubea ante un comerciante y cede otorgando un descuento fuera de lista:",
                "opciones": {
                    "A": "Deja que cierre la venta para no desautorizarlo frente al cliente y al salir le corrige el error para futuras visitas.",
                    "B": "Interviene con tacto modelando la negociación, defiende la lista oficial cerrando el pedido y da feedback privado al salir.",
                    "C": "Pide al comerciante un momento aparte, aclara que el vendedor es nuevo y asume usted toda la gestión del cliente.",
                    "D": "Permite el descuento por única vez para no perder la cuenta y solicita luego autorización excepcional a Gerencia."
                }
            },
            3: {
                "enunciado": "Al cruzar la proyección semanal contra inventario detecta que una línea prioritaria de alta rentabilidad quebrará stock físico en 72 horas:",
                "opciones": {
                    "A": "Coordina con Logística y Compras reposición urgente, ajusta cuotas por canal prioritario y frena venta de stock inexistente.",
                    "B": "Avisa al equipo que venda sin restricción hoy y mañana, dejando que Almacén despache por orden de llegada hasta agotar.",
                    "C": "Bloquea de inmediato el código en la app de ventas para todos los clientes hasta que ingrese el nuevo cargamento.",
                    "D": "Pide a los asesores racionar verbalmente el producto entre sus mejores clientes sin modificar las cuotas semanales."
                }
            },
            4: {
                "enunciado": "Respecto a su liderazgo comercial y manejo de presión durante meses de fuerte contracción del mercado:",
                "opciones": {
                    "A": "En meses lentos prefiero enfocar el esfuerzo del equipo únicamente en los 20 clientes de mayor volumen por ruta.",
                    "B": "He sentido frustración ante caídas del mercado, pero mantengo serenidad, motivo a la tropa y reajusto tácticas de calle.",
                    "C": "Jamás en toda mi vida profesional he sentido presión, incertidumbre ni desánimo ante una meta de ventas exigente.",
                    "D": "Aumento la frecuencia de llamadas diarias de control para asegurar que nadie baje el ritmo por desmotivación."
                }
            },
            5: {
                "enunciado": "En auditoría de campo constata que un comerciante llenó la nevera exclusiva de la empresa con productos de la competencia directa:",
                "opciones": {
                    "A": "Toma foto y envía una carta formal de advertencia dando 7 días de plazo antes de retirar el equipo por incumplimiento.",
                    "B": "Le recuerda al vendedor de la ruta que debe resolver esa situación en su próxima visita sin confrontar usted al cliente.",
                    "C": "Negocia dejar un 20% del espacio para otras marcas a cambio de que el comerciante aumente su pedido semanal.",
                    "D": "Dialoga con el cliente recordando el comodato, reorganiza el equipo exclusivamente con su portafolio y levanta minuta."
                }
            },
            6: {
                "enunciado": "Al analizar las rutas nota cruces geográficos entre dos vendedores que elevan el costo de flete y retrasan los despachos:",
                "opciones": {
                    "A": "Mantiene los clientes antiguos con su vendedor actual por relación comercial y aplica la nueva zonificación solo a clientes nuevos.",
                    "B": "Ejecuta reingeniería de rutas, balancea clientes por día y zona, coordina ventanas con Distribución y capacita al equipo.",
                    "C": "Reasigna automáticamente los clientes en el sistema y envía el nuevo listado por correo para aplicarlo desde el lunes.",
                    "D": "Pide a los dos vendedores que acuerden entre ellos cómo intercambiar los clientes cruzados sin afectar sus comisiones."
                }
            },
            7: {
                "enunciado": "Al auditar cuentas por cobrar de una ruta foránea, varios clientes aseguran haber pagado en efectivo al vendedor hace 10 días:",
                "opciones": {
                    "A": "Abre auditoría formal de calle, coteja recibos físicos vs. depósitos, notifica a Gerencia y aplica medidas de saneamiento.",
                    "B": "Llama al vendedor en privado para darle 48 horas de plazo para consignar el efectivo antes de escalar el caso.",
                    "C": "Suspende preventivamente las comisiones del vendedor este mes mientras Cobranzas verifica los estados bancarios.",
                    "D": "Pide a los clientes enviar foto de los recibos por WhatsApp y continúa el recorrido normal hasta el cierre semanal."
                }
            },
            8: {
                "enunciado": "Son las 4:50 p.m. (sale a las 5:00 p.m.) y Gerencia de Ventas pide el reporte consolidado de indicadores y plan de acción de cierre:",
                "opciones": {
                    "A": "Asume la extensión horaria, consolida métricas de visita, efectividad, volumen y cobranza, y entrega el informe analítico.",
                    "B": "Envía las cifras brutas de volumen y cobranza a las 5:00 p.m. y ofrece entregar el plan de acción mañana a primera hora.",
                    "C": "Pide al administrador de ventas que envíe los cuadros automáticos del sistema para cumplir la hora sin extender jornada.",
                    "D": "Solicita presentar el consolidado mañana a las 8:00 a.m. para incluir los pedidos de última hora de las rutas foráneas."
                }
            },
            9: {
                "enunciado": "Sobre la objetividad técnica al evaluar el desempeño y calcular metas de su fuerza de ventas:",
                "opciones": {
                    "A": "Jamás en ninguno de mis empleos anteriores he tenido discrepancias con un vendedor ni cometido un error en comisiones.",
                    "B": "Doy mayor peso al volumen total facturado que a los indicadores secundarios de visitas o cobertura numérica.",
                    "C": "Evalúo con base en hechos, datos de campo, efectividad y cobranza, brindando retroalimentación formativa y transparente.",
                    "D": "Prefiero evaluar el desempeño de forma flexible considerando las dificultades particulares de cada territorio."
                }
            },
            10: {
                "enunciado": "El dueño de una cadena local le ofrece un incentivo personal si le autoriza una escala de precios especial por debajo de política:",
                "opciones": {
                    "A": "Rechaza el incentivo personal, pero eleva una solicitud formal a Gerencia para ver si se le puede otorgar un descuento por volumen.",
                    "B": "Declina la oferta con cortesía sin reportarla a Dirección para no dañar la relación comercial con una cadena importante.",
                    "C": "Le ofrece compensar el precio enviándole bonificaciones en mercancía o material POP sin tocar la lista oficial.",
                    "D": "Rechaza rotundamente la propuesta, defiende la política de precios y rentabilidad, y reporta el intento a Dirección General."
                }
            },
            11: {
                "enunciado": "En la reunión matutina nota al equipo desmotivado porque un competidor entró en la zona con precios agresivos:",
                "opciones": {
                    "A": "Escucha las quejas y solicita de inmediato a Gerencia igualar los precios del competidor para recuperar el ánimo.",
                    "B": "Recuerda al equipo que la cuota mensual no cambia y les exige redoblar las visitas diarias para compensar la baja.",
                    "C": "Analiza inteligencia de mercado, refuerza diferenciales de servicio y margen, arma planes por cliente y activa al equipo.",
                    "D": "Pide enfocarse temporalmente en los productos donde el competidor no tiene presencia hasta que pase la campaña."
                }
            },
            12: {
                "enunciado": "Un vendedor con excelente facturación evita sistemáticamente gestionar cobranzas y deja vencer facturas en su ruta:",
                "opciones": {
                    "A": "Asigna temporalmente la cobranza difícil de esa ruta a un analista administrativo para que el vendedor no pierda foco en venta.",
                    "B": "Lo acompaña en ruta, modela cobranza asertiva, refuerza que la venta cierra al cobrar y vincula incentivos a recuperación.",
                    "C": "Le aplica un memorando de advertencia indicando que si la mora supera el 15% será reasignado a una zona más pequeña.",
                    "D": "Bloquea automáticamente los códigos morosos de su ruta esperando que la caída en comisiones lo obligue a cobrar."
                }
            },
            13: {
                "enunciado": "En auditoría de campo comprueba que un mercaderista asignado a una tienda vitrina no cumple horario y deja los anaqueles vacíos:",
                "opciones": {
                    "A": "Levanta acta in situ con evidencia fotográfica, cita a retroalimentación, fija compromisos y aplica correctivo formal.",
                    "B": "Le llama por teléfono para advertirle que estuvo en la tienda y le da una última oportunidad esta semana sin levantar acta.",
                    "C": "Reubica al mercaderista a una ruta de tiendas pequeñas de menor impacto para evitar quejas del gerente de la vitrina.",
                    "D": "Acomoda los productos usted mismo en ese momento y reporta la falta a Talento Humano para que ellos decidan la sanción."
                }
            },
            14: {
                "enunciado": "En su relación con directivos comerciales y campañas corporativas en empleos anteriores:",
                "opciones": {
                    "A": "He tenido divergencias técnicas sobre campañas con gerentes, pero sustenté con data de calle y acaté la directriz final.",
                    "B": "Cuando una campaña no encaja con mi zona, la adapto parcialmente en campo para asegurar mejores resultados.",
                    "C": "Prefiero ejecutar las pautas exactas sin opinar demasiado para evitar roces con la gerencia comercial.",
                    "D": "En todas las empresas donde laboré tuve directores comerciales absolutamente perfectos sin errores de juicio."
                }
            },
            15: {
                "enunciado": "Al auditar activos comerciales detecta 5 neveras ubicadas en negocios que no cumplen el volumen mínimo de compra exigido:",
                "opciones": {
                    "A": "Mantiene los equipos allí durante 60 días adicionales mientras el vendedor intenta reactivar la compra con promociones.",
                    "B": "Reubica estratégicamente los activos a puntos de alto tráfico, formaliza nuevas actas de comodato y optimiza el retorno.",
                    "C": "Deja los equipos en esos comercios para evitar el costo logístico de retiro y el roce comercial con los dueños.",
                    "D": "Solicita a Mercadeo que evalúe si conviene bajar el volumen mínimo exigido para zonas de menor poder adquisitivo."
                }
            },
            16: {
                "enunciado": "Un asesor pide autorizar despacho a un cliente con 45 días de mora asegurando que pagará el viernes de palabra:",
                "opciones": {
                    "A": "Autoriza un despacho pequeño del 25% para mantener al cliente activo y asegurar que tenga mercancía para generar caja.",
                    "B": "Eleva la solicitud a Gerencia Administrativa trasladando la responsabilidad de aprobar o rechazar la excepción.",
                    "C": "Aprueba el despacho si el asesor firma una carta de compromiso asumiendo el seguimiento diario hasta el viernes.",
                    "D": "Rechaza la liberación, respalda la política de crédito, orienta a negociar abono previo y supedita el pedido a regularización."
                }
            },
            17: {
                "enunciado": "Fallos repetidos en despachos de ruta están generando devoluciones y quejas de clientes por entregas incompletas o tardías:",
                "opciones": {
                    "A": "Instala mesas de trabajo con Logística, concilia ventanas de entrega, audita picking y diseña planes de despacho eficientes.",
                    "B": "Envía un informe semanal de quejas a Gerencia General señalando el impacto que las fallas de Logística causan en ventas.",
                    "C": "Instruye a los vendedores para que prometan plazos de entrega más largos (72 horas) y así amortiguar los retrasos.",
                    "D": "Pide a los asesores clave que retiren pedidos urgentes en sus vehículos personales para no perder a los mejores clientes."
                }
            },
            18: {
                "enunciado": "Dos supervisores de zona se disputan un cliente mayorista de alto volumen ubicado justo en el límite territorial:",
                "opciones": {
                    "A": "Asigna el cliente al supervisor que logró el primer contacto comercial sin alterar la zonificación general.",
                    "B": "Analiza zonificación formal, eficiencia de reparto e historial, dirime con criterio técnico objetivo y asienta por escrito.",
                    "C": "Propone compartir la atención durante un trimestre para ver cuál de los dos logra mayor crecimiento en la cuenta.",
                    "D": "Escala el conflicto a Gerencia General para que tome la decisión final y evitar que alguno sienta favoritismo."
                }
            },
            19: {
                "enunciado": "Sobre la confidencialidad de bases de datos de clientes, planes de negocio y márgenes comerciales:",
                "opciones": {
                    "A": "Comparto los márgenes generales por marca con los vendedores para que prioricen las líneas más rentables.",
                    "B": "Jamás en toda mi vida profesional he sentido la mínima curiosidad por mirar una información comercial ajena.",
                    "C": "Resguardo bases de datos, cifras de venta y acuerdos comerciales con estricto sigilo, lealtad y reserva profesional.",
                    "D": "Guardo copias de las bases de datos de clientes en mi teléfono personal para consultarlas rápido durante viajes."
                }
            },
            20: {
                "enunciado": "Al revisar herramientas de trabajo nota que varios vendedores operan con teléfonos dañados que retrasan la carga de pedidos:",
                "opciones": {
                    "A": "Les pide usar temporalmente sus teléfonos personales mientras la empresa aprueba el presupuesto de reposición.",
                    "B": "Les indica pasar los pedidos por llamada telefónica a oficina al final del día hasta que Sistemas repare los equipos.",
                    "C": "Gestiona oportunamente con Gerencia y Sistemas reposición y mantenimiento, asegurando continuidad y eficiencia en ruta.",
                    "D": "Anota la novedad en el informe mensual de gestión para que Administración incluya el gasto en el próximo trimestre."
                }
            },
            21: {
                "enunciado": "Al lanzar una campaña promocional, detecta que los vendedores no la comunican bien y guardan el material POP en sus morrales:",
                "opciones": {
                    "A": "Envía un recordatorio enérgico por el grupo de WhatsApp exigiendo fotos diarias de material POP instalado.",
                    "B": "Aplica un descuento en el puntaje del concurso mensual a quienes no cumplan la meta de colocación de POP.",
                    "C": "Sale a la calle con su equipo, modela la ejecución en punto de venta, supervisa instalación y audita impacto en volumen.",
                    "D": "Reasigna la instalación del material POP exclusivamente a los mercaderistas para que los vendedores se enfoquen en facturar."
                }
            },
            22: {
                "enunciado": "En una ruta foránea identifica que un nuevo competidor está captando clientes clave ofreciendo crédito a 60 días:",
                "opciones": {
                    "A": "Solicita autorización urgente para ofrecer 45 días de crédito a los clientes amenazados y frenar la fuga de inmediato.",
                    "B": "Levanta data de campo (precios, surtido, condiciones), informa a Gerencia y formula planes de fidelización y valor.",
                    "C": "Enfoca al equipo en captar clientes nuevos en otros sectores para compensar el volumen que se pierda en esa zona.",
                    "D": "Espera un mes para verificar si el competidor logra sostener financieramente ese plazo de 60 días antes de reaccionar."
                }
            },
            23: {
                "enunciado": "Al auditar liquidaciones semanales nota que un asesor retuvo durante 48 horas efectivo cobrado en divisas antes de ingresarlo:",
                "opciones": {
                    "A": "Interviene de inmediato, audita la ruta completa, exige ingreso a caja, levanta expediente a Gerencia y aplica medidas.",
                    "B": "Verifica que el monto esté completo y le hace una advertencia escrita indicando que no puede repetirse bajo ningún motivo.",
                    "C": "Le retira temporalmente la facultad de cobrar en efectivo y exige que sus clientes paguen solo por transferencia.",
                    "D": "Acepta la explicación si el asesor justifica que tuvo problemas de traslado y cierra el caso tras confirmar el depósito."
                }
            },
            24: {
                "enunciado": "Sobre su autocontrol emocional ante objeciones agresivas o reclamos subidos de tono de clientes clave en campo:",
                "opciones": {
                    "A": "Mantengo una postura firme y elevo ligeramente el tono si es necesario para marcar límites de respeto en el local.",
                    "B": "He enfrentado comerciantes difíciles y situaciones tensas, pero mantengo serenidad, empatía y negociación basada en valor.",
                    "C": "Poseo una templanza inalterable; absolutamente ningún conflicto comercial, insulto ni problema me ha estresado jamás.",
                    "D": "Prefiero retirarme educadamente del negocio cuando el cliente está alterado y retomar la conversación al día siguiente."
                }
            },
            25: {
                "enunciado": "Un asesor sugiere cobrar en efectivo facturas a crédito y reportarlas al cierre de mes para 'aprovechar el flujo' temporalmente:",
                "opciones": {
                    "A": "Rechaza la idea en privado y le advierte que si llega a hacerlo será despedido, pero lo mantiene en su ruta normal.",
                    "B": "Le cambia de zona inmediatamente hacia una ruta de solo contado sin escalar el comentario a la Dirección General.",
                    "C": "Le pide a Cobranzas que audite más seguido a ese vendedor sin mencionar la conversación sostenida con él.",
                    "D": "Rechaza categóricamente la propuesta, advierte su carácter grave, lo separa de cobranza y reporta a Dirección General."
                }
            },
            26: {
                "enunciado": "Debe diseñar el plan de crecimiento anual para un cliente de altísimo valor estratégico en su territorio:",
                "opciones": {
                    "A": "Le propone un aumento lineal del 20% en su compra mensual a cambio de prioridad en despachos y material POP.",
                    "B": "Analiza su sell-out, diseña combos rentables, optimiza visibilidad en góndola y acuerda metas conjuntas de crecimiento.",
                    "C": "Le ofrece ampliar su línea de crédito y plazo de pago para que pueda comprar volúmenes mayores cada semana.",
                    "D": "Asigna al vendedor con más experiencia para visitarlo dos veces por semana y asegurar que nunca le falte stock."
                }
            },
            27: {
                "enunciado": "Se requiere extender la jornada hasta las 7:00 p.m. para liderar la reunión de alineación estratégica y cierre comercial:",
                "opciones": {
                    "A": "Envía las metas por correo a las 5:00 p.m. y realiza una reunión breve de 20 minutos a primera hora del día siguiente.",
                    "B": "Lidera la sesión con energía y profesionalismo, consolida estrategias territoriales y asegura el compromiso del equipo.",
                    "C": "Realiza la reunión de forma virtual por videollamada para que los vendedores puedan conectarse desde sus casas.",
                    "D": "Reúne únicamente a los supervisores hasta las 7:00 p.m. y les pide replicar los acuerdos a sus equipos mañana."
                }
            },
            28: {
                "enunciado": "Respecto al control de carpetas de ruta, censos de clientes y planillas de cobranza que maneja su equipo:",
                "opciones": {
                    "A": "Mantiene carpetas, censos y planillas actualizadas, organizadas y foliadas, asegurando control documental y trazabilidad.",
                    "B": "Confía en los respaldos digitales del sistema administrativo y revisa las planillas físicas solo en cierres trimestrales.",
                    "C": "Delega el archivo y orden de las carpetas comerciales en el asistente de ventas sin realizar auditorías periódicas.",
                    "D": "Revisa únicamente las planillas de cobranza por ser de riesgo financiero y deja los censos a criterio de cada vendedor."
                }
            },
            29: {
                "enunciado": "En su relación con otros coordinadores de ventas cuando otro equipo gana el premio regional del mes:",
                "opciones": {
                    "A": "Jamás en toda mi vida profesional he sentido la mínima envidia, recelo ni inconformidad cuando premian a otro líder.",
                    "B": "A veces siento sana emulación o deseo de liderar, pero me enfoco en hacer mi equipo más rentable y disciplinado.",
                    "C": "Analizo si el territorio del otro coordinador tiene clientes más grandes o menos competencia antes de comparar cifras.",
                    "D": "Me enfoco estrictamente en superar mis propios presupuestos sin prestar mayor atención a los resultados de otras zonas."
                }
            },
            30: {
                "enunciado": "Gerencia General le encomienda auditar en reserva sospechas de triangulación de pedidos y cobros ficticios en una zona vecina:",
                "opciones": {
                    "A": "Avisa al supervisor vecino que hará un acompañamiento de rutina para no generar mal ambiente al visitar sus clientes.",
                    "B": "Revisa únicamente los reportes en oficina y llama por teléfono a 5 clientes al azar para no exponerse en la calle.",
                    "C": "Ejecuta auditoría de calle con sigilo: visita clientes, coteja facturas vs. saldos y entregas, y reporta solo a Gerencia.",
                    "D": "Sugiere a Gerencia asignar la auditoría al departamento de Auditoría Interna para evitar conflictos entre pares."
                }
            }
        }
    },

    # =========================================================================
    # 17. COORDINADOR ADMINISTRATIVO DE AGENCIA (CJS-COA) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "17_COORDINADOR_ADMINISTRATIVO_DE_AGENCIA": {
        "codigo": "CJS-COA",
        "titulo": "EVALUACIÓN PSICOTÉCNICA SITUACIONAL EN COORDINACIÓN ADMINISTRATIVA DE AGENCIA",
        "instrucciones": "Lea con atención cada situación gerencial y operativa de la agencia. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de actuar; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "Al recibir la recaudación diaria en divisas de la analista de cobranzas para custodia, detecta un billete de $50 presuntamente falso:",
                "opciones": {
                    "A": "Se lo devuelve a la analista para que ella ubique al cliente o vendedor y gestione el cambio antes de cerrar caja.",
                    "B": "Lo aparta en un sobre sin levantar acta mientras confirma en el banco al día siguiente si realmente es falso.",
                    "C": "Recibe el lote completo descontando $50 del recibo y le da 48 horas a la analista para reponer la diferencia.",
                    "D": "Retiene el billete bajo protocolo de verificación, levanta minuta con la analista, ajusta el recibo y notifica a Gerencia."
                }
            },
            2: {
                "enunciado": "En el cierre diario de liquidación y caja a las 5:00 p.m., el sistema arroja una diferencia de $120 entre facturas liquidadas y cobranzas:",
                "opciones": {
                    "A": "Cierra la caja registrando los $120 como partida pendiente por aclarar para revisarla con calma mañana a primera hora.",
                    "B": "Extiende la jornada, revisa recibo por recibo contra órdenes de despacho, ubica el origen y deja el cierre saneado.",
                    "C": "Pide al cajero y a la analista de cobranzas que se queden revisando solos mientras usted atiende pendientes gerenciales.",
                    "D": "Emite el reporte de cierre con la diferencia de $120 abierta notificando a sede central que se conciliará esta semana."
                }
            },
            3: {
                "enunciado": "Almacén informa que la flota de reparto se quedó sin combustible a mitad de jornada y la partida mensual de flota ya se agotó:",
                "opciones": {
                    "A": "Analiza el gasto acumulado, gestiona partida de contingencia justificada con Gerencia General y audita el consumo de flota.",
                    "B": "Toma fondos de otra partida operativa con saldo disponible para surtir hoy y regulariza el traslado a fin de mes.",
                    "C": "Pausa las rutas foráneas por hoy y despacha únicamente clientes locales cercanos hasta que sede central envíe fondos.",
                    "D": "Autoriza surtir con caja chica sin límite de monto para no frenar despachos y envía las facturas mañana a Gerencia."
                }
            },
            4: {
                "enunciado": "Respecto a su desempeño y temple durante cierres operativos, arqueos y auditorías fiscales en la agencia:",
                "opciones": {
                    "A": "Prefiero revisar personalmente cada arqueo diario para evitar que errores de analistas comprometan mi gestión.",
                    "B": "He vivido momentos de alta exigencia en cierres y auditorías, pero mantengo precisión numérica y calma en el equipo.",
                    "C": "Jamás en toda mi vida laboral he sentido cansancio, presión ni estrés ante un descuadre contable.",
                    "D": "Cuando hay auditoría, priorizo entregar los soportes solicitados rápido aunque deba ordenar el archivo después."
                }
            },
            5: {
                "enunciado": "En revisión de deberes formales detecta que varios comprobantes de retención de IVA e ISLR no se emitieron a tiempo en portal:",
                "opciones": {
                    "A": "Los emite con fecha actual sin reportar el retraso a sede central para evitar alarmas, dado que el impuesto se pagará.",
                    "B": "Avisa al analista responsable que regularice los comprobantes durante la semana y verifica en el cierre mensual.",
                    "C": "Consulta con el contador externo si conviene incluir esas facturas en el período siguiente para evitar extemporaneidad.",
                    "D": "Cuantifica el impacto fiscal, transmite las retenciones extemporáneas de inmediato y reporta el correctivo a Gerencia."
                }
            },
            6: {
                "enunciado": "Hay fricción fuerte entre Ventas y el facturador de la agencia porque pedidos prioritarios no se imprimieron a tiempo para almacén:",
                "opciones": {
                    "A": "Exige al facturador imprimir de inmediato todos los pedidos que reclame Ventas para destrabar el conflicto rápido.",
                    "B": "Respalda al facturador recordando a Ventas que deben respetar el orden estricto de llegada de los pedidos.",
                    "C": "Interviene revisando la cola pendiente, prioriza según itinerario real de camiones y fija una ventana coordinada de corte.",
                    "D": "Reúne a los supervisores al final del día para que acuerden nuevas reglas sin modificar la cola actual de facturación."
                }
            },
            7: {
                "enunciado": "Al auditar caja chica de la agencia encuentra vales provisionales firmados por empleados con más de 15 días sin facturas de respaldo:",
                "opciones": {
                    "A": "Envía un correo a los empleados involucrados dándoles 5 días hábiles para consignar facturas antes de levantar acta.",
                    "B": "Frena nuevas entregas de fondos, exige facturas legales o reembolso inmediato y reporta la desviación a Gerencia General.",
                    "C": "Permite reponer el fondo de caja chica por el monto restante dejando los vales vencidos en una carpeta de seguimiento.",
                    "D": "Descuenta automáticamente los vales en la próxima nómina sin levantar acta formal para resolver el descuadre rápido."
                }
            },
            8: {
                "enunciado": "A las 8:00 a.m. debe emitir estados de cuenta bancarios para Cobranzas, pero el internet corporativo está caído:",
                "opciones": {
                    "A": "Activa conexión de respaldo, consulta saldos por banca móvil autorizada y emite listado preliminar para no frenar cobranza.",
                    "B": "Pausa la liberación de pedidos retenidos hasta que el proveedor restablezca el internet de oficina.",
                    "C": "Autoriza liberar pedidos únicamente de clientes antiguos con captura legible y concilia en cuanto vuelva el sistema.",
                    "D": "Pide a sede central que descarguen los estados de cuenta y los envíen por WhatsApp a la analista de la agencia."
                }
            },
            9: {
                "enunciado": "Respecto a la precisión y el rigor en el manejo de fondos y arqueos de la agencia:",
                "opciones": {
                    "A": "Jamás en toda mi carrera administrativa he tenido un solo centavo de diferencia en un arqueo o conciliación.",
                    "B": "Si una diferencia de caja es menor a $2 por redondeo de vuelto, la compenso sin abrir investigaciones extensas.",
                    "C": "Cuando detecto una diferencia en caja o libros, ejecuto un arqueo exhaustivo hasta identificar la causa exacta.",
                    "D": "Delego el arqueo diario en el cajero principal y realizo mi verificación personal únicamente los viernes."
                }
            },
            10: {
                "enunciado": "Un funcionario público se presenta exigiendo una 'colaboración en productos' para no levantar acta por supuestas fallas en cartelera fiscal:",
                "opciones": {
                    "A": "Le explica con cortesía que la agencia no tiene autorización para regalar mercancía y le pide esperar a que llegue el gerente.",
                    "B": "Le ofrece un pequeño descuento en una compra formal con factura para mantener una relación cordial con el ente.",
                    "C": "Revisa si realmente falta algo en cartelera y le pide unos días de plazo informal para corregir antes de levantar acta.",
                    "D": "Solicita el acta de inspección por escrito, exhibe recaudos legales al día y contacta de inmediato a Jurídica y Gerencia."
                }
            },
            11: {
                "enunciado": "El inventario físico de la agencia arroja una pérdida significativa en productos de alta rotación respecto al sistema:",
                "opciones": {
                    "A": "Ordena un segundo conteo general el fin de semana antes de notificar el resultado preliminar a sede central.",
                    "B": "Pide al Jefe de Almacén un informe explicativo en 48 horas para anexarlo al ajuste contable del mes.",
                    "C": "Lidera auditoría cruzada de entradas, salidas y despachos, revisa cámaras con control interno y formaliza informe patrimonial.",
                    "D": "Aplica el ajuste en sistema para no frenar la facturación de mañana y abre una investigación interna posterior."
                }
            },
            12: {
                "enunciado": "Debe comunicar al personal de la agencia un cambio estricto en políticas de horas extras y control biométrico:",
                "opciones": {
                    "A": "Publica la circular oficial en cartelera y pide a cada supervisor que la haga firmar por su equipo.",
                    "B": "Convoca reunión operativa, explica con claridad los lineamientos, aclara dudas y aplica seguimiento equitativo.",
                    "C": "Aclara al equipo que la norma viene de sede central y que usted intentará ser flexible en casos justificados.",
                    "D": "Comunica la medida primero a los empleados con más incidencias de retraso antes de hacerla general."
                }
            },
            13: {
                "enunciado": "Llega una gandola de reposición a la agencia pero la factura de origen presenta errores en cantidades y precios unitarios:",
                "opciones": {
                    "A": "Recibe físicamente, coteja contra orden de compra, emite nota de recepción con lo real y notifica a Compras para corrección.",
                    "B": "Retiene la gandola sin descargar en el patio hasta que sede central envíe la factura refacturada por correo.",
                    "C": "Descarga la mercancía y la deja en cuarentena sin ingresar a sistema hasta que llegue la nota de crédito.",
                    "D": "Ingresa la factura tal como vino para habilitar la venta hoy y envía un correo a Compras reportando las diferencias."
                }
            },
            14: {
                "enunciado": "En su relación con las directrices de la Gerencia General y presupuestos asignados en empleos previos:",
                "opciones": {
                    "A": "He tenido discrepancias de enfoque sobre presupuestos con superiores, sustentando con balances y acatando la línea final.",
                    "B": "Cuando un recorte presupuestario afecta la operación local, prefiero reasignar partidas menores sin consultar cada detalle.",
                    "C": "A veces sede central no percibe las urgencias diarias de una agencia, por lo que actúo primero y justifico después.",
                    "D": "En todas las empresas donde trabajé tuve directores y gerentes totalmente perfectos sin ningún defecto."
                }
            },
            15: {
                "enunciado": "Detecta que un lote de facturas a crédito ya despachadas no tiene el soporte de recepción firmado y sellado por los clientes:",
                "opciones": {
                    "A": "Notifica a Cobranzas para que confirmen telefónicamente con los clientes que recibieron la carga conforme.",
                    "B": "Pide a los choferes de ruta que pasen recolectando las firmas faltantes en su próximo recorrido semanal.",
                    "C": "Levanta inventario de facturas sin soporte, coordina recolección urgente con Ventas y retiene comisiones hasta regularizar.",
                    "D": "Archiva las facturas en una carpeta de 'pendientes por firma' para completarlas antes de la auditoría anual."
                }
            },
            16: {
                "enunciado": "Al consolidar novedades de nómina de la agencia nota horas extras cargadas a un trabajador sin aprobación del jefe de área:",
                "opciones": {
                    "A": "Aprueba las horas si el registro biométrico confirma que el trabajador efectivamente permaneció en la sede.",
                    "B": "Deja las horas en espera y llama al jefe de área para que le envíe la aprobación por WhatsApp antes de cerrar.",
                    "C": "Paga las horas en esta quincena para no afectar al trabajador y solicita luego al jefe justificar el exceso.",
                    "D": "Excluye el concepto no autorizado de la prenómina, valida formalmente con el jefe de área y ajusta con transparencia."
                }
            },
            17: {
                "enunciado": "Gerencia General solicita un plan para reducir en un 10% los gastos operativos fijos de la agencia:",
                "opciones": {
                    "A": "Audita cada partida (servicios, consumibles, mantenimiento), identifica gastos superfluos y propone recortes viables.",
                    "B": "Aplica un recorte parejo del 10% a todas las partidas presupuestarias de la agencia para cumplir la meta rápido.",
                    "C": "Propone diferir mantenimientos preventivos menores para el trimestre siguiente y así mostrar el ahorro inmediato.",
                    "D": "Responde con un informe demostrando que los costos actuales son mínimos y solicita mantener el presupuesto intacto."
                }
            },
            18: {
                "enunciado": "Ocurre un apagón eléctrico prolongado en la agencia durante el cierre de facturación de la tarde:",
                "opciones": {
                    "A": "Espera dos horas a que regrese la energía y, si no vuelve, reprograma todos los despachos para el mediodía siguiente.",
                    "B": "Activa contingencia (planta eléctrica o facturación manual autorizada con libro de control) asegurando continuidad de flota.",
                    "C": "Solicita a sede central que facturen remotamente los pedidos de la agencia y envíen los PDF por teléfono.",
                    "D": "Despacha únicamente los pedidos que ya estaban impresos antes del corte y pausa el resto hasta mañana."
                }
            },
            19: {
                "enunciado": "Sobre la reserva y custodia de información financiera, recaudación diaria y sueldos de la agencia:",
                "opciones": {
                    "A": "Comparto los montos diarios de facturación con el equipo de oficina para motivarlos con el cumplimiento de meta.",
                    "B": "Jamás en toda mi vida he sentido la mínima tentación ni interés por enterarme de información privada.",
                    "C": "Custodio recaudación, salarios y márgenes bajo estricto sigilo profesional y claves de acceso protegidas.",
                    "D": "Dejo los reportes financieros de la agencia en una carpeta compartida accesible solo para supervisores locales."
                }
            },
            20: {
                "enunciado": "Al revisar cuentas por cobrar detecta una factura de alto monto a un cliente corporativo con 45 días vencidos sin gestión:",
                "opciones": {
                    "A": "Envía el estado de cuenta al asesor de ventas pidiéndole que gestione el cobro en su próxima visita semanal.",
                    "B": "Mantiene el código activo mientras envía un recordatorio cordial por correo al departamento de pagos del cliente.",
                    "C": "Emite estado de cuenta formal, bloquea nueva facturación en sistema y coordina reunión de cobro con el representante.",
                    "D": "Remite el expediente directamente a Cobranza Legal de sede central por superar el límite de 30 días."
                }
            },
            21: {
                "enunciado": "El sistema administrativo está extremadamente lento y el facturador no logra emitir los despachos de la flota secundaria:",
                "opciones": {
                    "A": "Abre un ticket a Sistemas y espera respuesta técnica antes de tomar otras medidas para no saturar la red.",
                    "B": "Pide al facturador trabajar en orden estricto de llegada de pedidos aunque las rutas lejanas salgan más tarde.",
                    "C": "Autoriza pre-cargar los camiones basándose en las notas de pedido mientras el sistema permite imprimir facturas.",
                    "D": "Coordina soporte prioritario con Sistemas, prioriza facturación de rutas foráneas distantes y redistribuye estaciones."
                }
            },
            22: {
                "enunciado": "Al realizar el arqueo semanal de divisas para entrega a relación interna constata un faltante de $100 en caja fuerte:",
                "opciones": {
                    "A": "Revisa los registros durante 24 horas en reserva antes de notificar a sede central por si fue un error de conteo.",
                    "B": "Levanta acta formal de arqueo, revisa entradas/salidas y accesos a caja fuerte, y notifica a Gerencia y Auditoría.",
                    "C": "Cierra la entrega semanal con el monto real presente y anota $100 en tránsito mientras entrevista a los custodios.",
                    "D": "Solicita a los dos custodios con acceso a la caja que dividan y repongan el faltante ese mismo día."
                }
            },
            23: {
                "enunciado": "Los permisos de bomberos y sanidad de la agencia vencen la próxima semana y faltan inspecciones técnicas:",
                "opciones": {
                    "A": "Consolida recaudos, programa inspecciones, tramita pagos de tasas y mantiene cartelera con constancias de trámite.",
                    "B": "Delega el seguimiento completo en el asistente administrativo y revisa el estatus únicamente el día del vencimiento.",
                    "C": "Paga las tasas municipales primero para tener el recibo y programa las inspecciones para el mes siguiente.",
                    "D": "Notifica a sede central para que el departamento Legal gestione la renovación directamente ante los entes."
                }
            },
            24: {
                "enunciado": "Sobre su manejo de tensiones cuando un subordinado comete un descuido operativo que retrasa a toda la agencia:",
                "opciones": {
                    "A": "Corrijo la falla en el momento frente al equipo para que todos vean cómo debe ejecutarse correctamente el proceso.",
                    "B": "Siento molestia comprensible ante descuidos, pero corrijo en privado con apego a normas y sin perder el respeto.",
                    "C": "Tengo una paciencia absoluta e inalterable; absolutamente ningún conflicto ni error humano me ha enfadado jamás.",
                    "D": "Asumo la corrección personalmente para salir rápido del atraso y dejo la conversación pendiente para la evaluación anual."
                }
            },
            25: {
                "enunciado": "Un cliente acude con una factura ya pagada exigiendo entrega inmediata, pero en almacén no hay stock físico disponible:",
                "opciones": {
                    "A": "Le ofrece mercancía similar del mismo valor de otro SKU para que no se vaya con las manos vacías hoy.",
                    "B": "Le pide regresar dentro de 48 horas cuando llegue la gandola de reposición sin ofrecer alternativas adicionales.",
                    "C": "Le solicita a Almacén apartar unidades de otro pedido aún no retirado para resolverle a este cliente que está presente.",
                    "D": "Atiende con cortesía, revisa cronograma de reposición, ofrece entrega prioritaria o gestiona nota de crédito formal."
                }
            },
            26: {
                "enunciado": "Logística solicita aprobar el pago de facturas de fletes externos que presentan kilometrajes muy superiores a lo habitual:",
                "opciones": {
                    "A": "Aprueba el pago por esta vez si el Jefe de Logística ya firmó el visto bueno en la factura original.",
                    "B": "Retiene las facturas observadas, solicita auditoría de rutas y guías a Logística y autoriza solo lo justificado.",
                    "C": "Paga únicamente el kilometraje estándar habitual descontando el excedente sin esperar aclaratoria de Logística.",
                    "D": "Remite las facturas directamente a sede central para que Administración decida si aprueba el sobrecosto."
                }
            },
            27: {
                "enunciado": "Una gandola con mercancía de alto valor se retrasa y llegará a la agencia a las 9:00 p.m. requiriendo recepción y custodia:",
                "opciones": {
                    "A": "Instruye al vigilante y al jefe de almacén para que reciban la unidad y usted audita los papeles mañana a las 7:30 a.m.",
                    "B": "Asume la extensión horaria con liderazgo, coordina seguridad del recinto, supervisa recepción y garantiza resguardo.",
                    "C": "Coordina que la gandola pernocte cerrada dentro del patio bajo vigilancia y se descargue mañana a primera hora.",
                    "D": "Pide al transportista esperar en un estacionamiento cercano y presentarse a las 7:00 a.m. para evitar costos nocturnos."
                }
            },
            28: {
                "enunciado": "Debe presentar el informe mensual de gestión de la agencia (gastos, cobranza, inventarios y nómina) a Gerencia General:",
                "opciones": {
                    "A": "Estructura un informe ejecutivo con análisis de desvíos, ejecución presupuestaria, recaudación y recomendaciones.",
                    "B": "Envía las cuatro hojas de cálculo generadas por cada departamento en un solo correo para revisión directa.",
                    "C": "Presenta los indicadores positivos principales en diapositivas y deja los desvíos presupuestarios en un archivo anexo.",
                    "D": "Resume el mes en un correo de una página destacando únicamente las variaciones mayores al 15%."
                }
            },
            29: {
                "enunciado": "En su relación con otros coordinadores de agencia cuando se comparan resultados corporativos:",
                "opciones": {
                    "A": "Nunca en mi vida profesional he sentido la menor inconformidad ni desacuerdo frente a decisiones directivas.",
                    "B": "He tenido discrepancias legítimas con directrices centrales, canalizándolas formalmente con propuestas sustentadas.",
                    "C": "Considero que a veces las metas corporativas no toman en cuenta las desventajas logísticas de ciertas regiones.",
                    "D": "Me concentro estrictamente en los indicadores de mi agencia sin comparar mi gestión con la de otras sedes."
                }
            },
            30: {
                "enunciado": "Gerencia General le pide investigar en reserva sospechas de fuga de inventario en el área de despacho de su agencia:",
                "opciones": {
                    "A": "Avisa al Jefe de Almacén para que juntos realicen una revisión sorpresa a los camiones al final del día.",
                    "B": "Aumenta la presencia física en el patio durante una semana para disuadir posibles hurtos sin levantar expediente.",
                    "C": "Ejecuta auditoría con confidencialidad, recopila evidencias en libros y cámaras, y reporta reservadamente a Gerencia.",
                    "D": "Solicita a Gerencia que envíe un auditor de sede central para no comprometer el clima laboral de su equipo."
                }
            }
        }
    },

    # =========================================================================
    # 18. COORDINADOR DE PROCESOS (CJS-CPR) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "18_COORDINADOR_DE_PROCESOS": {
        "codigo": "CJS-CPR",
        "titulo": "EVALUACIÓN PSICOTÉCNICA SITUACIONAL EN COORDINACIÓN DE PROCESOS",
        "instrucciones": "Lea con detenimiento cada situación operativa, de auditoría interna y estandarización de procesos. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de actuar; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "Al auditar Facturación y Liquidación detecta que los analistas aplican criterios distintos para emitir Notas de Débito por fletes:",
                "opciones": {
                    "A": "Envía un correo recordando el criterio que considera más adecuado y revisa el mes siguiente si lo adoptaron.",
                    "B": "Deja que el líder de Facturación defina el criterio interno mientras usted se enfoca en procesos de mayor impacto.",
                    "C": "Solicita a Sistemas bloquear el módulo de Notas de Débito hasta que todos los analistas firmen un nuevo manual.",
                    "D": "Mapea el flujo actual, diseña procedimiento estándar con el líder, valida con Gerencia y capacita al equipo."
                }
            },
            2: {
                "enunciado": "En revisión semanal de Abonos y Sobrantes nota que un cajero presenta un sobrante recurrente de divisas sin explicación clara:",
                "opciones": {
                    "A": "Registra los sobrantes en una cuenta de ingresos varios y pide al cajero llevar mayor cuidado al dar vueltos.",
                    "B": "Frena la autorización, audita transacciones de la semana buscando el origen, levanta minuta y reporta a Gerencia.",
                    "C": "Espera una semana adicional para confirmar si algún cliente reclama un vuelto antes de escalar la observación.",
                    "D": "Notifica únicamente al supervisor directo de caja para que él realice un arqueo sorpresa sin abrir informe formal."
                }
            },
            3: {
                "enunciado": "Al revisar Devoluciones Manuales del mes constata que el 40% carece del soporte físico firmado por Almacén y Administración:",
                "opciones": {
                    "A": "Levanta no conformidad, frena validación sin soporte, audita inventario físico con Almacén e implementa plan correctivo.",
                    "B": "Aprueba las devoluciones de clientes antiguos para no trancar el cierre y exige firma estricta a partir del mes próximo.",
                    "C": "Devuelve las planillas al área de Liquidación dándoles 5 días hábiles para recolectar todas las firmas faltantes.",
                    "D": "Reporta el 40% en el informe mensual de procesos sin detener el flujo operativo actual."
                }
            },
            4: {
                "enunciado": "Respecto a su manejo de la resistencia y controversias al auditar malas prácticas arraigadas en los departamentos:",
                "opciones": {
                    "A": "Prefiero presentar los hallazgos directamente a Gerencia General para que sea Dirección quien imponga los cambios.",
                    "B": "He sentido resistencia al corregir prácticas arraigadas, pero mantengo firmeza metodológica, respeto y pedagogía.",
                    "C": "Jamás en toda mi vida profesional he sentido frustración, duda ni cansancio mental al implementar un proceso.",
                    "D": "A veces flexibilizo pasos secundarios del manual para lograr que los líderes acepten los controles principales."
                }
            },
            5: {
                "enunciado": "En revisión mensual de Caja Moneda Extranjera detecta compras de suministros pagadas en divisas solo con notas de entrega informales:",
                "opciones": {
                    "A": "Valida los gastos si los suministros existen físicamente en oficina y advierte que no se aceptarán notas el próximo mes.",
                    "B": "Solicita al encargado de caja ir a los comercios a cambiar las notas de entrega por facturas fiscales antes de cerrar.",
                    "C": "Reclasifica los gastos como no deducibles en contabilidad sin modificar el procedimiento actual de caja chica.",
                    "D": "Levanta arqueo con observación fiscal, establece protocolo de legalización y fija norma estricta para caja chica."
                }
            },
            6: {
                "enunciado": "Detecta que Compras emite órdenes sin validar existencia física en almacén, generando sobrestock en productos lentos:",
                "opciones": {
                    "A": "Envía a Compras un reporte semanal de productos lentos para que lo consulten antes de emitir nuevas órdenes.",
                    "B": "Propone a Gerencia exigir firma del Jefe de Almacén en cada orden de compra física antes de enviarla al proveedor.",
                    "C": "Diseña e implementa flujo integrado Compras-Inventarios con validación de stock mínimo/máximo antes de autorizar órdenes.",
                    "D": "Recomienda reducir un 20% el presupuesto mensual de Compras hasta que baje el nivel de sobrestock actual."
                }
            },
            7: {
                "enunciado": "En revisión mensual de movimientos internos observa 15 ajustes manuales de inventario realizados sin memorando de justificación:",
                "opciones": {
                    "A": "Audita cada ajuste contra conteos físicos, identifica usuarios ejecutores, exige justificaciones y restringe accesos.",
                    "B": "Pide al Jefe de Almacén un memorando resumen justificando los 15 ajustes juntos para regularizar el archivo.",
                    "C": "Bloquea el permiso de ajustes manuales a todos los usuarios de inmediato y luego investiga los 15 movimientos.",
                    "D": "Revisa únicamente los 3 ajustes de mayor monto monetario para validar si hubo impacto patrimonial relevante."
                }
            },
            8: {
                "enunciado": "Son las 5:45 p.m. (sale a las 6:00 p.m.) y Gerencia General pide el informe de conciliación de procesos para junta mañana temprano:",
                "opciones": {
                    "A": "Asume la extensión horaria, consolida métricas administrativas, valida indicadores de cierre y entrega informe ejecutivo.",
                    "B": "Envía el borrador con las áreas ya auditadas a las 6:00 p.m. y completa las restantes antes de las 8:00 a.m.",
                    "C": "Entrega únicamente el resumen de hallazgos críticos en un correo breve y ofrece el informe completo para el mediodía.",
                    "D": "Solicita a los líderes de área enviar sus propios resúmenes directos a Gerencia para cumplir la hora."
                }
            },
            9: {
                "enunciado": "Sobre la imparcialidad técnica y objetividad cuando le corresponde auditar áreas dirigidas por compañeros cercanos:",
                "opciones": {
                    "A": "Jamás en ninguno de mis empleos anteriores he cometido un error de análisis ni tenido un sesgo al auditar.",
                    "B": "Si detecto fallas menores en áreas de colegas cercanos, les doy oportunidad de corregirlas antes de emitir el informe.",
                    "C": "Evalúo estrictamente con base en datos, manuales y evidencias documentales, manteniendo total imparcialidad técnica.",
                    "D": "Prefiero que otro miembro de control de gestión revise los procesos críticos de áreas con las que tengo mucha cercanía."
                }
            },
            10: {
                "enunciado": "Un líder de área le sugiere suavizar en el informe mensual los retrasos graves de su departamento en conciliación bancaria:",
                "opciones": {
                    "A": "Incluye los retrasos en el informe pero redactados de forma general sin señalar directamente al departamento responsable.",
                    "B": "Le concede 48 horas para ponerse al día antes de cerrar el informe y así reportar un estatus más favorable.",
                    "C": "Reporta los retrasos tal cual y añade una sección justificando que el área tiene exceso de carga laboral.",
                    "D": "Rechaza maquillar el informe, reafirma ética de control de gestión y presenta la realidad con su plan de acción."
                }
            },
            11: {
                "enunciado": "Al implementar un nuevo proceso digital de liquidación de rutas, los analistas antiguos se resisten y siguen usando hojas manuales:",
                "opciones": {
                    "A": "Permite usar ambos métodos durante un mes mientras se adaptan gradualmente a la nueva plataforma.",
                    "B": "Reporta la resistencia a Talento Humano solicitando amonestaciones formales para forzar el cumplimiento inmediato.",
                    "C": "Ejecuta sesiones prácticas de capacitación, demuestra cómo reduce carga laboral, acompaña transición y mide tiempos.",
                    "D": "Retira físicamente las hojas manuales de la oficina sin previo aviso para obligarlos a usar el sistema digital."
                }
            },
            12: {
                "enunciado": "En revisión mensual de conciliaciones bancarias detecta dos cuentas con partidas en tránsito mayores a 90 días sin aclarar:",
                "opciones": {
                    "A": "Recomienda al contador depurar esas partidas contra gastos o ingresos varios para limpiar los balances mensuales.",
                    "B": "Convoca al analista y al contador, reconstruye el histórico, exige soportes bancarios y establece saneamiento definitivo.",
                    "C": "Incluye la alerta en el informe mensual asignando al analista de conciliación la tarea de resolverlo antes del cierre anual.",
                    "D": "Solicita a los bancos los estados de cuenta originales de hace 90 días antes de reunir al equipo contable."
                }
            },
            13: {
                "enunciado": "Gerencia pide identificar cuellos de botella y fugas de tiempo en el ciclo Comercial-Facturación-Despacho:",
                "opciones": {
                    "A": "Levanta tiempos y movimientos por etapa, analiza integración de sistemas, ubica duplicidades y formula plan medible.",
                    "B": "Realiza entrevistas breves con los tres jefes de área para recopilar sus percepciones sobre dónde se tranca el flujo.",
                    "C": "Analiza únicamente los registros de horas de emisión de factura vs. hora de salida de camiones en el sistema.",
                    "D": "Propone implementar un nuevo software de seguimiento antes de diagnosticar los procesos actuales en sitio."
                }
            },
            14: {
                "enunciado": "En su relación con gerentes funcionales cuando se rediseñan procesos que alteran su rutina en empleos previos:",
                "opciones": {
                    "A": "He tenido divergencias técnicas sobre rediseños con gerentes, sustentando en indicadores y acatando la decisión final.",
                    "B": "Cuando un gerente rechaza un cambio, prefiero dejar el proceso como está para no generar bloqueos operativos.",
                    "C": "Aplico estrictamente los manuales corporativos sin ceder a ajustes locales aunque los gerentes insistan.",
                    "D": "En todas las empresas donde laboré tuve directores y jefes perfectos que jamás cometieron errores de proceso."
                }
            },
            15: {
                "enunciado": "Al auditar Cobranzas detecta que no notifican a tiempo la lista de clientes bloqueados a Ventas, causando pedidos rechazados:",
                "opciones": {
                    "A": "Establece que Cobranzas envíe manualmente un correo diario a las 8:00 a.m. con copia a Gerencia de Ventas.",
                    "B": "Diseña alerta diaria automatizada de clientes bloqueados en el sistema, fija responsable de corte y capacita a Ventas.",
                    "C": "Recomienda que los vendedores consulten por teléfono a Cobranzas antes de visitar clientes con historial de mora.",
                    "D": "Incluye la falla en el informe de procesos para que ambas gerencias acuerden cómo mejorar su comunicación."
                }
            },
            16: {
                "enunciado": "Detecta que el personal administrativo de nuevo ingreso comete errores repetidos digitando facturas y notas de crédito:",
                "opciones": {
                    "A": "Diseña y dirige inducción técnica estructurada en el sistema, evalúa aprendizaje y hace seguimiento a la curva de error.",
                    "B": "Elabora un manual en PDF actualizado y lo envía por correo a todos los nuevos ingresos para que lo estudien.",
                    "C": "Asigna a un analista antiguo la tarea de revisar el 100% de las facturas de los nuevos antes de imprimirlas.",
                    "D": "Notifica a Talento Humano que el perfil seleccionado no domina el sistema y sugiere revisar el proceso de captación."
                }
            },
            17: {
                "enunciado": "Al revisar abonos de clientes en el sistema encuentra recibos provisionales aplicados sin cruce contra estados bancarios:",
                "opciones": {
                    "A": "Solicita a Cobranzas adjuntar las capturas bancarias de esos recibos antes del cierre mensual para completar el archivo.",
                    "B": "Reversa todos los abonos sin cruce bancario de inmediato aunque eso bloquee pedidos en curso de los clientes.",
                    "C": "Verifica la comprobación bancaria real antes de autorizar aplicación, identifica pendientes y formaliza validación semanal.",
                    "D": "Permite la aplicación provisional por 48 horas siempre que el cliente tenga historial de pago solvente."
                }
            },
            18: {
                "enunciado": "Dos jefaturas discuten sobre quién debe custodiar y archivar físicamente las guías de despacho selladas por los clientes:",
                "opciones": {
                    "A": "Propone dividir el archivo: Logística guarda las guías del mes en curso y Administración archiva los meses cerrados.",
                    "B": "Analiza flujo documental, normativa legal y cadena de custodia, define alcance en manual y somete resolución a Gerencia.",
                    "C": "Asigna la custodia al departamento que tenga mayor espacio físico disponible en sus archivadores actuales.",
                    "D": "Sugiere escanear todas las guías al llegar y desechar el papel para eliminar la disputa por el archivo físico."
                }
            },
            19: {
                "enunciado": "Sobre la confidencialidad de auditorías de procesos, márgenes y estadísticas internas corporativas:",
                "opciones": {
                    "A": "Comparto los resultados de eficiencia de un departamento con otros líderes para fomentar mejora competitiva.",
                    "B": "Jamás en toda mi vida profesional he sentido la mínima curiosidad por mirar un informe que no me corresponda.",
                    "C": "Manejo estadísticas, auditorías y datos administrativos bajo estricta reserva, ética y seguridad de la información.",
                    "D": "Guardo los informes de auditoría en mi correo personal como respaldo adicional ante posibles fallas del servidor."
                }
            },
            20: {
                "enunciado": "En el módulo de Inventarios detecta artículos con costo promedio negativo por errores en la secuencia de registro:",
                "opciones": {
                    "A": "Pide a Sistemas correr un ajuste automático que coloque en cero los costos negativos para no dañar los reportes.",
                    "B": "Notifica a Contabilidad para que ajusten el costo promedio manualmente al cierre del ejercicio fiscal.",
                    "C": "Rastrea la secuencia de transacciones que causó el error, coordina recálculo con Contabilidad/Sistemas y estandariza carga.",
                    "D": "Bloquea temporalmente la facturación de esos artículos hasta que Compras ingrese nuevas facturas que nivelen el costo."
                }
            },
            21: {
                "enunciado": "En Devoluciones Automáticas el sistema rechaza notas de crédito por diferencias de centavos entre precio de venta y devolución:",
                "opciones": {
                    "A": "Ajusta parametrización de tolerancia de redondeo junto a Sistemas, documenta la regla técnica y evita reprocesos.",
                    "B": "Instruye a los analistas a procesar esas devoluciones de forma manual mientras Sistemas actualiza la versión del ERP.",
                    "C": "Solicita a Facturación redondear todos los precios de lista a números enteros sin decimales para eliminar el fallo.",
                    "D": "Autoriza absorber las diferencias de centavos en una cuenta puente contable al final de cada semana."
                }
            },
            22: {
                "enunciado": "Debe presentar el informe periódico de control y verificación de procesos a la Gerencia General:",
                "opciones": {
                    "A": "Envía el checklist de auditorías completadas indicando porcentaje de cumplimiento general por departamento.",
                    "B": "Consolida auditorías realizadas (devoluciones, cajas, bancos), desvíos, estatus de planes de acción e impacto en eficiencia.",
                    "C": "Presenta únicamente los hallazgos críticos con impacto monetario omitiendo observaciones operativas menores.",
                    "D": "Adjunta todas las minutas individuales firmadas en el mes para que Gerencia revise el detalle de cada área."
                }
            },
            23: {
                "enunciado": "Al auditar recepción de compras detecta que Almacén ingresa mercancía disponible sin que el proveedor entregue factura o nota:",
                "opciones": {
                    "A": "Implementa recepción ciega controlada y prohíbe ingreso a inventario disponible sin documento mercantil legal.",
                    "B": "Permite el ingreso físico a inventario disponible pero fija un plazo máximo de 24 horas para consignar la factura.",
                    "C": "Reporta la falla a Compras para que exijan a los proveedores enviar siempre los papeles con el transportista.",
                    "D": "Crea una bodega virtual en sistema para esos ingresos sin bloquear la venta inmediata de productos urgentes."
                }
            },
            24: {
                "enunciado": "Sobre su autocontrol emocional al detectar una irregularidad grave o posible fraude durante una auditoría interna:",
                "opciones": {
                    "A": "Confronto de inmediato al responsable en su puesto de trabajo para obtener una confesión antes de que borre pruebas.",
                    "B": "He enfrentado hallazgos delicados, pero mantengo serenidad, objetividad, reserva y sigo el protocolo formal.",
                    "C": "Poseo una templanza inalterable; absolutamente ningún hallazgo de auditoría ni conflicto me ha estresado jamás.",
                    "D": "Detengo la auditoría de inmediato y entrego los papeles sin concluir a Gerencia para no involucrarme en denuncias."
                }
            },
            25: {
                "enunciado": "Un supervisor le pide aprobar en el informe mensual devoluciones manuales sin soporte físico, asegurando responder de palabra:",
                "opciones": {
                    "A": "Las aprueba condicionalmente anotando que el supervisor asumió la responsabilidad verbal de consignar soportes luego.",
                    "B": "Le da 24 horas de plazo antes de emitir el informe para que consiga las firmas y no aparezca la no conformidad.",
                    "C": "Consulta con Gerencia Administrativa si autorizan pasar por alto el soporte físico por tratarse de un supervisor antiguo.",
                    "D": "Rechaza aprobar sin soporte reglamentario, reafirma obligatoriedad de firmas y asienta la no conformidad en el informe."
                }
            },
            26: {
                "enunciado": "Al auditar caja chica en moneda extranjera detecta préstamos personales provisionales a empleados anotados en papelitos:",
                "opciones": {
                    "A": "Exige que los empleados devuelvan el dinero antes de la quincena y cierra el hallazgo sin escalarlo a Gerencia.",
                    "B": "Frena la práctica irregular, exige restitución formal, levanta acta de auditoría a Gerencia y estandariza custodia.",
                    "C": "Formaliza los papelitos convirtiéndolos en vales de caja chica numerados para que al menos tengan control contable.",
                    "D": "Notifica a Talento Humano para que descuenten los montos por nómina sin alterar la rutina actual de caja."
                }
            },
            27: {
                "enunciado": "Presidencia ordena un arqueo imprevisto de almacén al final de la tarde por un descuadre masivo, extendiendo su jornada:",
                "opciones": {
                    "A": "Inicia el conteo de las áreas críticas hasta las 6:30 p.m. y precinta el almacén para continuar mañana a las 7:00 a.m.",
                    "B": "Asume la extensión con rigor técnico, ejecuta conteo y validación en sistema y entrega informe reservado a Presidencia.",
                    "C": "Organiza a los almacenistas para que cuenten mientras usted valida los movimientos en sistema desde su oficina.",
                    "D": "Propone realizar el arqueo el sábado en la mañana con el almacén cerrado para evitar errores por cansancio."
                }
            },
            28: {
                "enunciado": "Respecto al resguardo y actualización de flujogramas, manuales de cargos y procedimientos de la empresa:",
                "opciones": {
                    "A": "Mantiene flujogramas y manuales actualizados con control de versiones físico y digital, accesibles a líderes y auditorías.",
                    "B": "Actualiza los manuales únicamente una vez al año durante la revisión general de políticas corporativas.",
                    "C": "Guarda los manuales solo en su computadora personal para evitar que otros modifiquen los textos oficiales.",
                    "D": "Entrega copias impresas al ingresar personal nuevo y confía en que cada jefe mantenga actualizados sus cambios."
                }
            },
            29: {
                "enunciado": "En su relación con otros coordinadores cuando alguien recibe felicitaciones o ascensos en la empresa:",
                "opciones": {
                    "A": "Jamás en toda mi vida profesional he sentido la mínima envidia, molestia ni recelo ante ascensos de colegas.",
                    "B": "A veces siento sana emulación ante reconocimientos ajenos, enfocándome en lograr procesos eficientes y blindados.",
                    "C": "Considero que el área de procesos suele ser menos popular porque nuestro trabajo implica señalar fallas a otros.",
                    "D": "Me concentro estrictamente en mis auditorías sin prestar atención a los reconocimientos de otros departamentos."
                }
            },
            30: {
                "enunciado": "Presidencia le encomienda auditar en reserva presunta manipulación de ajustes administrativos en la Gerencia de Compras:",
                "opciones": {
                    "A": "Pide al Gerente de Compras los expedientes de los últimos tres meses bajo el pretexto de una actualización de manuales.",
                    "B": "Audita únicamente los ajustes mayores a $2.000 desde el sistema sin revisar expedientes físicos para mantener reserva.",
                    "C": "Ejecuta auditoría con sigilo: coteja compras vs. entradas, valida precios y ajustes, y reporta reservadamente a Presidencia.",
                    "D": "Recomienda a Presidencia contratar una auditoría forense externa por involucrar a una gerencia de alto nivel."
                }
            }
        }
    },

    # =========================================================================
    # 19. COORDINADOR DE TALENTO HUMANO (CJS-CTH) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "19_COORDINADOR_DE_TALENTO_HUMANO": {
        "codigo": "CJS-CTH",
        "titulo": "EVALUACIÓN PSICOTÉCNICA SITUACIONAL EN COORDINACIÓN DE TALENTO HUMANO",
        "instrucciones": "Lea con atención cada situación laboral, de gestión de personas y normativa legal. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de actuar; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "Un supervisor operativo pide contratar de inmediato a un familiar como chofer de reparto saltándose pruebas psicotécnicas y examen médico:",
                "opciones": {
                    "A": "Le permite ingresar a prueba por una semana mientras se completan las pruebas y el examen médico para cubrir la ruta urgente.",
                    "B": "Le realiza únicamente el examen médico por seguridad vial y omite las pruebas psicotécnicas por venir recomendado.",
                    "C": "Eleva la solicitud a Gerencia General para que decidan si autorizan la excepción de ingreso por urgencia operativa.",
                    "D": "Explica con firmeza que las políticas de selección y seguridad son obligatorias e incorpora al candidato al proceso regular."
                }
            },
            2: {
                "enunciado": "Al procesar la prenómina quincenal, un trabajador reclama que le descontaron la cuota de un préstamo que pidió aplazar verbalmente:",
                "opciones": {
                    "A": "Suspende el descuento en esta quincena por única vez y le pide traer la solicitud escrita firmada antes del viernes.",
                    "B": "Revisa el contrato firmado, explica que todo ajuste exige solicitud escrita con aval de Gerencia, aplica el descuento y orienta el trámite.",
                    "C": "Reduce el descuento al 50% en esta quincena para aliviar su flujo personal mientras Gerencia aprueba el aplazamiento.",
                    "D": "Le remite directamente con la Gerencia Administrativa para que ellos autoricen por correo si se reversa el descuento."
                }
            },
            3: {
                "enunciado": "Al auditar expedientes del personal de almacén detecta que 6 trabajadores tienen el certificado de salud y manipulación de alimentos vencido:",
                "opciones": {
                    "A": "Levanta relación inmediata, coordina con Almacén jornadas de renovación médica ante Sanidad y gestiona la regularización.",
                    "B": "Notifica a los 6 trabajadores que tienen 15 días hábiles para renovar sus certificados por cuenta propia en su tiempo libre.",
                    "C": "Suspende temporalmente a los 6 trabajadores de sus labores sin goce de sueldo hasta que consignen el certificado vigente.",
                    "D": "Reubica temporalmente a los 6 trabajadores a tareas administrativas mientras programan la cita médica del próximo mes."
                }
            },
            4: {
                "enunciado": "Respecto a su control emocional al mediar despidos, sanciones o reclamos tensos entre colaboradores:",
                "opciones": {
                    "A": "Cuando un colaborador llega muy alterado, prefiero pedirle que regrese al día siguiente para conversar con más calma.",
                    "B": "He sentido desgaste emocional mediando conflictos o despidos, pero mantengo compostura, empatía y firmeza institucional.",
                    "C": "Jamás en toda mi vida laboral he sentido tensión, duda ni agotamiento mental al resolver un conflicto entre empleados.",
                    "D": "Prefiero canalizar las sanciones graves únicamente por escrito para evitar discusiones cara a cara innecesarias."
                }
            },
            5: {
                "enunciado": "Dos líderes departamentales sostienen una discusión fuerte en el pasillo que paraliza la coordinación entre Almacén y Ventas:",
                "opciones": {
                    "A": "Emite una amonestación escrita inmediata a ambos líderes por alterar el orden laboral en áreas comunes.",
                    "B": "Conversa primero por separado con el líder que tiene mejor trato para entender el origen y luego decide si los reúne.",
                    "C": "Informa el incidente a la Gerencia General para que sea la Dirección quien llame la atención a ambos jefes.",
                    "D": "Convoca a ambos a sesión privada de mediación, analiza causas objetivas, establece acuerdos respetuosos y levanta acta."
                }
            },
            6: {
                "enunciado": "El comité sugiere suspender la premiación del 'Empleado del Mes' y cumpleañeros porque hay alta carga operativa en almacén:",
                "opciones": {
                    "A": "Acepta posponer el reconocimiento para el final del trimestre y acumular los tres meses en un solo evento.",
                    "B": "Defiende el valor del bienestar, coordina una pausa breve y planificada sin frenar productividad y ejecuta el reconocimiento.",
                    "C": "Envía únicamente una tarjeta digital por el grupo de WhatsApp para cumplir la fecha sin detener la jornada.",
                    "D": "Realiza el evento solo con el personal de oficina y entrega los obsequios del personal operativo al salir de turno."
                }
            },
            7: {
                "enunciado": "Debe procesar la liquidación de prestaciones sociales de un colaborador que renunció voluntariamente tras 3 años de servicio:",
                "opciones": {
                    "A": "Calcula conceptos de ley con exactitud, prepara finiquito documentado, convoca al trabajador y formaliza pago y descargo.",
                    "B": "Entrega un cálculo preliminar para que el trabajador lo firme primero y luego tramita la orden de pago ante Administración.",
                    "C": "Aplica el cálculo estándar del sistema de nómina sin auditar manualmente vacaciones fraccionadas para agilizar el cierre.",
                    "D": "Pide al trabajador esperar al cierre de mes para incluir su liquidación en el lote general de pagos administrativos."
                }
            },
            8: {
                "enunciado": "Son las 4:55 p.m. (sale a las 5:00 p.m.) y Gerencia General pide la prenómina consolidada e incidencias para autorizar pagos mañana:",
                "opciones": {
                    "A": "Asume la extensión horaria, verifica asistencia, horas extras y préstamos, y entrega la prenómina auditada a tiempo.",
                    "B": "Envía la prenómina base sin incluir las horas extras de los últimos dos días, ofreciendo compensarlas en la próxima quincena.",
                    "C": "Solicita a Gerencia entregar el consolidado mañana a las 8:00 a.m. para revisar con calma y evitar errores de pago.",
                    "D": "Pide al asistente de nómina enviar el archivo borrador tal como está para cumplir la hora y revisarlo mañana."
                }
            },
            9: {
                "enunciado": "Sobre la confidencialidad de expedientes de personal, amonestaciones y escalas salariales de la compañía:",
                "opciones": {
                    "A": "Jamás en toda mi vida profesional he sentido la mínima curiosidad ni he mirado un expediente ajeno fuera de mi función.",
                    "B": "Comparto los rangos salariales de cada cargo con los supervisores para que puedan orientar a sus equipos en evaluaciones.",
                    "C": "Custodio información salarial, expedientes y datos familiares bajo estricta reserva, ética profesional y archivo bajo llave.",
                    "D": "Mantengo los expedientes en formato digital en la nube personal de trabajo para responder consultas rápidas desde casa."
                }
            },
            10: {
                "enunciado": "Un colaborador solicita en privado que no le descuenten en nómina un adelanto de sueldo, prometiendo pagarlo en efectivo a fin de mes:",
                "opciones": {
                    "A": "Le indica que si trae una autorización firmada por su supervisor directo puede aplazar el descuento para la próxima quincena.",
                    "B": "Divide el descuento en dos quincenas para aliviarle el impacto sin alterar el registro contable del adelanto.",
                    "C": "Consulta con Tesorería si aceptan recibir el efectivo al cierre de mes antes de aplicar el descuento automático.",
                    "D": "Rechaza la propuesta, explica la obligatoriedad de transparencia en remuneraciones y aplica el descuento según cronograma."
                }
            },
            11: {
                "enunciado": "Al revisar evaluaciones de desempeño nota que varios supervisores calificaron a todo su equipo con la nota máxima sin observaciones:",
                "opciones": {
                    "A": "Archiva las evaluaciones tal como las entregaron para respetar el criterio de cada supervisor sobre su personal.",
                    "B": "Devuelve los formatos por correo indicando que deben bajar al menos un 20% de las notas para que parezca más realista.",
                    "C": "Se reúne con los supervisores, explica criterios objetivos, valor del feedback y exige evaluaciones basadas en resultados reales.",
                    "D": "Toma esas evaluaciones como referencia general y realiza usted mismo una entrevista rápida a los trabajadores."
                }
            },
            12: {
                "enunciado": "Se presenta un inspector del Ministerio del Trabajo solicitando solvencia laboral, registros de asistencia y contratos del personal:",
                "opciones": {
                    "A": "Solicita al inspector esperar en recepción mientras llama al abogado laboral externo para que atienda la visita.",
                    "B": "Atiende con profesionalismo, suministra documentación formal solicitada, levanta minuta de visita y notifica a Gerencia y Legal.",
                    "C": "Entrega únicamente la solvencia laboral y pide prórroga formal de 5 días para consignar los contratos y asistencias.",
                    "D": "Delega la atención inicial en el asistente de RRHH mientras usted verifica que todos los contratos estén firmados."
                }
            },
            13: {
                "enunciado": "Para el plan anual de capacitación, los empleados piden talleres de manejo de estrés y liderazgo, pero Dirección prioriza productividad:",
                "opciones": {
                    "A": "Estructura un plan equilibrado que integre competencias técnicas de productividad con módulos de bienestar y relaciones humanas.",
                    "B": "Ejecuta únicamente los cursos técnicos de productividad solicitados por Dirección para asegurar la aprobación del presupuesto.",
                    "C": "Propone impartir los talleres técnicos en horario laboral y los de bienestar los sábados de forma voluntaria.",
                    "D": "Asigna 50% del presupuesto a cada solicitud sin vincular los talleres de bienestar con indicadores de desempeño."
                }
            },
            14: {
                "enunciado": "En su relación con directivos respecto a sanciones disciplinarias o desvinculaciones en empleos anteriores:",
                "opciones": {
                    "A": "He tenido divergencias técnicas sobre sanciones con directivos, presentando soportes legales y acatando la decisión final.",
                    "B": "Cuando un directivo insiste en una desvinculación apresurada, la ejecuto dejando constancia escrita de mi opinión.",
                    "C": "A veces las gerencias operativas piden sanciones sin expediente previo, por lo que prefiero frenar todo hasta tener pruebas.",
                    "D": "En todas las empresas donde laboré tuve gerentes generales absolutamente perfectos y libres de fallas humanas."
                }
            },
            15: {
                "enunciado": "Al auditar expedientes nota que el 30% carece de actas de matrimonio y partidas de nacimiento de hijos del personal:",
                "opciones": {
                    "A": "Envía un correo general invitando a los trabajadores a consignar esos documentos cuando tengan oportunidad.",
                    "B": "Organiza jornada interna de actualización con circular, fecha límite y seguimiento para garantizar beneficios de ley.",
                    "C": "Actualiza únicamente los expedientes de los empleados nuevos y deja los antiguos para el cierre anual.",
                    "D": "Retiene el pago de beneficios familiares hasta que cada trabajador consigne su carpeta completa."
                }
            },
            16: {
                "enunciado": "Se acerca el aniversario de la empresa y fin de año, pero Gerencia asigna un presupuesto muy restringido para actividades:",
                "opciones": {
                    "A": "Propone cancelar las celebraciones y repartir ese presupuesto reducido como un pequeño bono en efectivo en nómina.",
                    "B": "Solicita a Gerencia ampliar el presupuesto demostrando que los costos actuales no alcanzan para un evento tradicional.",
                    "C": "Organiza una actividad sencilla solo para el personal administrativo por ser un grupo más pequeño y manejable.",
                    "D": "Diseña un plan creativo y austero: torneos internos, reconocimientos de antigüedad y convenios sin exceder costos."
                }
            },
            17: {
                "enunciado": "Un supervisor exige que 5 nuevos ingresos pasen directo al andén a cargar sin recibir la inducción de seguridad y políticas:",
                "opciones": {
                    "A": "Hace valer el protocolo: imparte inducción de políticas y seguridad integral y entrega personal capacitado evitando accidentes.",
                    "B": "Reduce la inducción a 10 minutos rápidos en el pasillo para que puedan incorporarse casi de inmediato a la carga.",
                    "C": "Permite que trabajen hoy en el andén bajo supervisión cercana y programa la inducción formal para el lunes siguiente.",
                    "D": "Les entrega el manual impreso para que lo lean en su hora de almuerzo y firmen la constancia de inducción en la tarde."
                }
            },
            18: {
                "enunciado": "Un colaborador acude a Talento Humano denunciando presunto acoso laboral por parte de su jefe inmediato:",
                "opciones": {
                    "A": "Llama de inmediato al jefe inmediato para confrontarlo en una reunión conjunta con el trabajador y aclarar el malentendido.",
                    "B": "Recibe la denuncia con empatía y confidencialidad, activa protocolo de investigación, toma declaraciones y reporta a Dirección.",
                    "C": "Sugiere al colaborador solicitar un traslado interno a otro departamento para resolver la tensión de forma rápida.",
                    "D": "Le pide al colaborador reunir pruebas escritas durante un mes antes de abrir un expediente formal contra una jefatura."
                }
            },
            19: {
                "enunciado": "Sobre la administración y resguardo de dotaciones de uniformes, premios de rifas y presupuestos de bienestar:",
                "opciones": {
                    "A": "Mantengo los uniformes sobrantes en oficina sin inventario formal para entregarlos rápido cuando alguien lo necesite.",
                    "B": "Jamás en toda mi vida he sentido el más mínimo deseo de tomar un premio ni beneficio que no me corresponda.",
                    "C": "Administro dotaciones, premios y recursos con total transparencia, rindiendo cuentas con facturas y actas de entrega.",
                    "D": "Delego el control y entrega de uniformes en el almacén general sin auditar las actas firmadas por el personal."
                }
            },
            20: {
                "enunciado": "Debe presentar el informe periódico de Talento Humano a la Junta Directiva (rotación, ausentismo, contrataciones y capacitaciones):",
                "opciones": {
                    "A": "Envía el listado numérico de ingresos, egresos y faltas del mes sin análisis de causas ni recomendaciones.",
                    "B": "Destaca principalmente las actividades de bienestar y contrataciones exitosas, resumiendo la rotación en un dato global.",
                    "C": "Consolida métricas objetivas de gestión humana, análisis de clima, efectividad de formación y propuestas de mejora.",
                    "D": "Presenta las cifras de nómina total y deja los indicadores de rotación y clima para la reunión semestral."
                }
            },
            21: {
                "enunciado": "Al revisar permisos médicos detecta un reposo consignado por un trabajador que presenta tachaduras y fecha alterada:",
                "opciones": {
                    "A": "Le pide al trabajador traer un reposo nuevo sin tachaduras en 48 horas sin levantar investigación formal.",
                    "B": "Rechaza el reposo y le descuenta los días de ausencia en nómina sin validar ante el centro de salud emisor.",
                    "C": "Consulta primero con el supervisor directo del trabajador para ver si confía en su palabra antes de validar el documento.",
                    "D": "Retiene aprobación, valida autenticidad ante la institución emisora según protocolo, levanta expediente y aplica medidas."
                }
            },
            22: {
                "enunciado": "Gerencia le pide gestionar convenios de salud o educación en beneficio de los colaboradores y sus familias:",
                "opciones": {
                    "A": "Pide cotizaciones a dos clínicas cercanas y firma con la que ofrezca el porcentaje de descuento más alto en consultas.",
                    "B": "Identifica necesidades reales del personal, negocia alianzas con tarifas preferenciales y difunde beneficios formalmente.",
                    "C": "Realiza una encuesta al personal y contrata exactamente el convenio que reciba más votos sin evaluar sostenibilidad.",
                    "D": "Sugiere mantener únicamente la póliza de seguro actual para evitar carga administrativa en convenios adicionales."
                }
            },
            23: {
                "enunciado": "Antes de dispersar la nómina detecta un error del software que duplicó el bono de puntualidad a un grupo de empleados:",
                "opciones": {
                    "A": "Notifica de inmediato a Sistemas y Administración, corrige la prenómina antes de dispersar y documenta el ajuste.",
                    "B": "Corrige manualmente los montos en el archivo bancario sin reportar la falla a Sistemas para no retrasar el pago.",
                    "C": "Deja pasar el pago duplicado para no retrasar la transferencia y lo descuenta automáticamente la próxima quincena.",
                    "D": "Pausa el pago de toda la nómina hasta que Sistemas emita un parche definitivo del software."
                }
            },
            24: {
                "enunciado": "Sobre su autocontrol emocional ante discusiones tensas o reclamos colectivos de trabajadores:",
                "opciones": {
                    "A": "Mantengo una postura rígida citando artículos de la ley laboral para cerrar rápido las discusiones acaloradas.",
                    "B": "He enfrentado reclamos complejos, pero mantengo autocontrol, apego al marco legal y postura serena y conciliadora.",
                    "C": "Poseo una templanza inalterable; absolutamente ningún conflicto ni reclamo laboral me ha incomodado jamás.",
                    "D": "Prefiero escuchar en silencio sin responder en el momento y enviar luego la respuesta oficial por circular."
                }
            },
            25: {
                "enunciado": "Un candidato a un cargo clave le ofrece $200 en efectivo si le facilita las preguntas psicotécnicas antes de la entrevista:",
                "opciones": {
                    "A": "Rechaza el dinero y continúa el proceso de selección normalmente evaluando si el candidato tiene buenas competencias.",
                    "B": "Descalifica al candidato en silencio sin escalar el hecho a Dirección para no generar un escándalo innecesario.",
                    "C": "Le advierte que eso está prohibido y le cambia a otra versión del test para darle una segunda oportunidad.",
                    "D": "Rechaza tajantemente la propuesta, descalifica de inmediato al candidato por vulneración ética y reporta a Dirección."
                }
            },
            26: {
                "enunciado": "Al auditar el reloj biométrico constata con video que un colaborador marca la entrada de un compañero ausente con su carnet:",
                "opciones": {
                    "A": "Llama en privado a ambos colaboradores para hacerles una advertencia verbal severa y descuenta el día al ausente.",
                    "B": "Levanta no conformidad con evidencia de video, notifica a la jefatura y activa procedimiento disciplinario de ley.",
                    "C": "Amonesta únicamente al trabajador ausente por no asistir y deja una nota preventiva al compañero que marcó.",
                    "D": "Informa al jefe de área para que él decida si aplica sanción o si lo resuelve internamente en su departamento."
                }
            },
            27: {
                "enunciado": "Un trabajador sufre un accidente en ruta foránea a las 4:50 p.m. y requiere coordinación urgente de ingreso a clínica:",
                "opciones": {
                    "A": "Envía los datos de la póliza al supervisor de transporte para que él acompañe el ingreso y da seguimiento mañana.",
                    "B": "Asume la contingencia con compromiso humano, gestiona admisión clínica, contacta familiares y acompaña hasta dejarlo a salvo.",
                    "C": "Realiza las llamadas de autorización a la aseguradora desde oficina hasta las 5:30 p.m. y delega el seguimiento nocturno.",
                    "D": "Indica a los familiares que lo ingresen por emergencia pública y que mañana la empresa tramita el reembolso."
                }
            },
            28: {
                "enunciado": "Respecto a la organización y custodia de los expedientes de personal en el archivo central:",
                "opciones": {
                    "A": "Mantiene expedientes ordenados alfabéticamente y por área, actualizados con contratos y evaluaciones, bajo llave.",
                    "B": "Guarda solo los contratos y documentos de identidad en físico y mantiene evaluaciones y permisos en carpetas sueltas.",
                    "C": "Permite libre acceso al archivador a los supervisores de área para que consulten datos de su personal cuando quieran.",
                    "D": "Actualiza los expedientes únicamente cuando un trabajador solicita constancia de trabajo o se desvincula."
                }
            },
            29: {
                "enunciado": "En su relación con otros coordinadores cuando alguien recibe elogios o ascensos dentro de la empresa:",
                "opciones": {
                    "A": "Jamás en toda mi vida profesional he sentido la mínima envidia o disconformidad cuando premian a otro jefe.",
                    "B": "A veces siento sana emulación o deseo de mayor visibilidad para RRHH, enfocándome en una gestión justa y excelente.",
                    "C": "Considero que el impacto de Talento Humano suele valorarse menos que las cifras inmediatas de ventas y finanzas.",
                    "D": "Me concentro estrictamente en mis indicadores de personal sin comparar mi reconocimiento con el de otros."
                }
            },
            30: {
                "enunciado": "Presidencia le encomienda auditar en reserva denuncias de cobros indebidos de viáticos y horas extras en una gerencia:",
                "opciones": {
                    "A": "Pide al gerente de esa área las hojas de ruta de los últimos dos meses explicando que es una actualización de nómina.",
                    "B": "Revisa únicamente las horas extras mayores a 20 horas mensuales para detectar los casos más obvios rápido.",
                    "C": "Ejecuta auditoría con sigilo: coteja biométricos vs. hojas de ruta y recibos, y entrega informe reservado a Presidencia.",
                    "D": "Sugiere a Presidencia que Auditoría Interna lidere la investigación para no afectar la confianza del personal en RRHH."
                }
            }
        }
    },

    # =========================================================================
    # 20. COORDINADOR DE OPERACIONES (CJS-COC) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "20_COORDINADOR_DE_OPERACIONES": {
        "codigo": "CJS-COC",
        "titulo": "EVALUACIÓN PSICOTÉCNICA EN COORDINACIÓN DE OPERACIONES COMERCIALES",
        "instrucciones": "Lea detenidamente cada situación gerencial y operativa. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de actuar; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "Al cierre mensual la Efectividad de Entrega cae al 78% y la Demanda Insatisfecha sube un 12% por cuellos de botella en el despacho matutino:",
                "opciones": {
                    "A": "Exige al Jefe de Almacén entrar una hora antes durante el próximo mes para acelerar la carga de camiones.",
                    "B": "Propone a Ventas ampliar las ventanas de entrega a 48 horas para recuperar el indicador de efectividad de inmediato.",
                    "C": "Envía el reporte mensual a Dirección explicando que el aumento de pedidos superó la capacidad actual del andén.",
                    "D": "Analiza causa raíz con Almacén y Distribución, implementa plan correctivo con ventanas escalonadas y hace seguimiento diario."
                }
            },
            2: {
                "enunciado": "Reparaciones mayores imprevistas de la flota exceden la partida mensual de mantenimiento asignada a la agencia:",
                "opciones": {
                    "A": "Autoriza las reparaciones urgentes usando fondos de otra partida operativa y regulariza el ajuste al cierre trimestral.",
                    "B": "Justifica detalladamente la variación por partida ante Administración, proyecta necesidad y gestiona autorización formal previa.",
                    "C": "Pausa la reparación de los camiones con fallas menores y repara solo los críticos hasta que abra el presupuesto nuevo.",
                    "D": "Negocia con el taller externo facturar la mitad este mes y la otra mitad el mes siguiente para no sobregirar la partida."
                }
            },
            3: {
                "enunciado": "Al auditar las instalaciones detecta que los permisos de bomberos y certificaciones sanitarias vencen en 15 días hábiles:",
                "opciones": {
                    "A": "Activa trámites de renovación de inmediato, audita extintores con Seguridad Industrial y asegura vigencia legal sin sanciones.",
                    "B": "Asigna la gestión al coordinador administrativo pidiéndole avisar si surge algún inconveniente antes del vencimiento.",
                    "C": "Paga las tasas de renovación primero para tener el recibo en cartelera y programa la inspección física el próximo mes.",
                    "D": "Informa a Legal en sede central para que ellos gestionen los permisos ante los entes correspondientes."
                }
            },
            4: {
                "enunciado": "Respecto a su desempeño y temple dirigiendo contingencias operativas simultáneas de alto impacto:",
                "opciones": {
                    "A": "Ante varias crisis a la vez, prefiero enfocarme personalmente en la más crítica y pausar los proyectos secundarios.",
                    "B": "He sentido alta presión ante contingencias simultáneas, pero mantengo claridad analítica, templanza y disciplina.",
                    "C": "Jamás en toda mi vida profesional he sentido estrés, fatiga ni dudas al tomar decisiones complejas de negocio.",
                    "D": "Delego la resolución operativa en los supervisores de área mientras yo me concentro en reportar a Dirección."
                }
            },
            5: {
                "enunciado": "En el almacén se acumula producto no conforme y material retornable sin clasificar, invadiendo pasillos peatonales:",
                "opciones": {
                    "A": "Instruye al Jefe de Almacén despejar los pasillos moviendo temporalmente el material al patio externo techado.",
                    "B": "Programa una jornada de orden y limpieza para el próximo sábado con el almacén cerrado para no frenar despachos.",
                    "C": "Llama la atención por escrito al equipo de almacén exigiendo que cumplan las normas de orden en 48 horas.",
                    "D": "Implementa estándares 5S de Seguridad, Orden y Limpieza, delimita áreas para mermas y retorna vacíos según plan."
                }
            },
            6: {
                "enunciado": "Detecta un retraso en la entrega de dotaciones y equipos de protección personal (EPP) al personal obrero de la agencia:",
                "opciones": {
                    "A": "Permite que continúen laborando con su dotación anterior desgastada mientras llega el pedido de sede central.",
                    "B": "Interviene con Talento Humano y Compras para agilizar entrega inmediata garantizando compromisos de seguridad industrial.",
                    "C": "Compra temporalmente los implementos más urgentes con caja chica local sin esperar la dotación corporativa.",
                    "D": "Envía un correo formal a Talento Humano dejando constancia del retraso para resguardar su responsabilidad operativa."
                }
            },
            7: {
                "enunciado": "La Dirección Comercial proyecta un crecimiento del 20% en volumen de ventas para el próximo trimestre en su zona:",
                "opciones": {
                    "A": "Elabora estudio de factibilidad operativa evaluando almacenaje, flota y presupuesto, y arma plan integral de soporte.",
                    "B": "Acepta el reto comercial y decide ir contratando fletes externos sobre la marcha si los camiones propios no alcanzan.",
                    "C": "Responde solicitando de inmediato un aumento del 20% en personal y camiones antes de avalar la proyección.",
                    "D": "Confía en que la capacidad instalada actual absorberá el incremento extendiendo una hora diaria el horario de despacho."
                }
            },
            8: {
                "enunciado": "Son las 4:55 p.m. (sale a las 5:00 p.m.) y una gandola primaria sufre un vuelco menor en el acceso bloqueando el portón principal:",
                "opciones": {
                    "A": "Asume liderazgo en sitio, coordina seguridad de personas, resguardo de carga, despeje vial y continuidad operativa.",
                    "B": "Activa al Supervisor de Logística y Seguridad para que atiendan el sitio y usted da seguimiento telefónico desde casa.",
                    "C": "Llama a Tránsito y al seguro, acordonando el área para que realicen el levantamiento mañana a primera hora.",
                    "D": "Instruye al personal despejar la entrada empujando la carga a un lado para no afectar la salida de los empleados."
                }
            },
            9: {
                "enunciado": "Sobre el rigor técnico en el control y ejecución presupuestaria de su agencia:",
                "opciones": {
                    "A": "Jamás en ninguno de mis cargos anteriores he tenido una variación de un centavo entre lo presupuestado y ejecutado.",
                    "B": "Mientras el presupuesto total anual de la agencia no se exceda, manejo con flexibilidad las variaciones entre partidas.",
                    "C": "Ejerzo control presupuestario riguroso, monitoreo desvíos en tiempo real y justifico cada requerimiento por rentabilidad.",
                    "D": "Delego el seguimiento detallado del presupuesto en el coordinador administrativo y reviso solo el cierre mensual."
                }
            },
            10: {
                "enunciado": "Un proveedor de transporte le ofrece una comisión privada para adjudicarle en exclusiva rutas foráneas con tarifas altas:",
                "opciones": {
                    "A": "Rechaza la comisión privada, pero evalúa sus tarifas junto a otros transportistas sin reportar el incidente a Dirección.",
                    "B": "Le responde que la adjudicación depende únicamente de licitación en sede central y corta la conversación.",
                    "C": "Descarta al proveedor en silencio de la lista de cotizaciones para evitar conflictos sin escalar el intento.",
                    "D": "Rechaza categóricamente la propuesta, defiende transparencia, licita bajo costo-eficiencia y reporta a Dirección General."
                }
            },
            11: {
                "enunciado": "Los tiempos de carga en almacén superan en un 40% el estándar corporativo establecido:",
                "opciones": {
                    "A": "Establece un bono de productividad por camión cargado rápido para incentivar a la cuadrilla a bajar los tiempos.",
                    "B": "Solicita contratar dos ayudantes adicionales para acelerar el ritmo de armado y montaje de pedidos.",
                    "C": "Implementa con el Jefe de Almacén mejora continua, optimiza pre-picking y capacita al personal para lograr el estándar.",
                    "D": "Fija una meta obligatoria de reducción del 40% en dos semanas advirtiendo evaluaciones de desempeño a los supervisores."
                }
            },
            12: {
                "enunciado": "Requiere transferir fondos de la partida de mantenimiento menor a la de combustible debido al aumento de rutas foráneas:",
                "opciones": {
                    "A": "Ejecuta el gasto de combustible con el saldo disponible de mantenimiento y envía la justificación al cierre del mes.",
                    "B": "Formula solicitud formal de reclasificación presupuestaria sustentando impacto operativo y espera aval de Gerencia General.",
                    "C": "Reduce temporalmente la frecuencia de visitas en las rutas más lejanas para no exceder la partida de combustible.",
                    "D": "Pide al coordinador administrativo ajustar el código contable de las facturas de combustible para no frenar la flota."
                }
            },
            13: {
                "enunciado": "Llega una inspección fiscal y parafiscal sorpresiva de entes gubernamentales a la agencia:",
                "opciones": {
                    "A": "Atiende con solvencia gerencial, presenta libros, solvencias y soportes de deberes formales, levantando minuta institucional.",
                    "B": "Delega la atención completa en el coordinador administrativo mientras usted continúa atendiendo la operación de patio.",
                    "C": "Pide a los fiscales esperar hasta que el equipo jurídico de sede central se conecte por videollamada para iniciar.",
                    "D": "Suministra únicamente los documentos exhibidos en cartelera y pide plazo legal para consignar el resto."
                }
            },
            14: {
                "enunciado": "En su relación con directores corporativos sobre asignación de inversiones y proyectos en empleos previos:",
                "opciones": {
                    "A": "He tenido divergencias técnicas sobre inversiones con directores, presentando factibilidad y acatando la directriz final.",
                    "B": "Cuando no aprueban una inversión operativa, prefiero ejecutar mejoras parciales con presupuesto corriente sin insistir.",
                    "C": "A veces las directrices centrales no se ajustan a la realidad regional, por lo que adapto los planes en mi sede.",
                    "D": "En todas las empresas donde laboré tuve juntas directivas absolutamente perfectas sin un solo error estratégico."
                }
            },
            15: {
                "enunciado": "En el seguimiento diario de inventarios detecta acumulación crítica de productos de baja rotación que vencen en 60 días:",
                "opciones": {
                    "A": "Notifica por correo a Gerencia Comercial la lista de lotes próximos a vencer para que ellos definan promociones.",
                    "B": "Diseña con Dirección Comercial plan dinámico de salida (combos, promociones, traslados) minimizando mermas y protegiendo capital.",
                    "C": "Solicita a Compras gestionar devolución al proveedor antes de pensar en reducir el margen con ofertas.",
                    "D": "Instruye a Ventas priorizar esos productos en la cuota semanal sin ofrecer descuentos adicionales para no afectar margen."
                }
            },
            16: {
                "enunciado": "Un grupo de trabajadores amenaza con paralizar los despachos por inconformidad con el cálculo de un beneficio contractual:",
                "opciones": {
                    "A": "Advierte que cualquier paralización injustificada acarreará sanciones legales y exige retomar labores antes de dialogar.",
                    "B": "Promete revisar el pago a favor de los trabajadores hoy mismo para destrabar la salida de camiones sin demoras.",
                    "C": "Delega la atención del conflicto completamente a Talento Humano para mantener la distancia gerencial.",
                    "D": "Instala mesa de diálogo con Talento Humano, revisa acuerdos con objetividad, aclara dudas con nómina y restablece operación."
                }
            },
            17: {
                "enunciado": "Al revisar el Plan de Seguridad Industrial nota que no se han hecho los simulacros anuales ni el mantenimiento a la red contra incendios:",
                "opciones": {
                    "A": "Prioriza y presupuesta mantenimiento de bombas y mangueras, programa simulacros con Bomberos y asegura estándares auditables.",
                    "B": "Programa primero el mantenimiento de extintores por ser más económico y deja la red de bombas para el próximo semestre.",
                    "C": "Realiza un simulacro interno rápido sin involucrar a Bomberos para cumplir el requisito documental del trimestre.",
                    "D": "Solicita a Seguridad Industrial de sede central que asuma el presupuesto y ejecución de ambas actividades."
                }
            },
            18: {
                "enunciado": "Se lanza una iniciativa corporativa para digitalizar el control de inventarios que cambia rutinas y genera resistencia local:",
                "opciones": {
                    "A": "Pide a sede central ser la última agencia en migrar para aprender primero de los errores que ocurran en otras sedes.",
                    "B": "Evalúa impacto en su área, lidera adopción tecnológica, capacita al equipo con Sistemas y alinea con metas del negocio.",
                    "C": "Delega la implementación en el Jefe de Almacén pidiéndole reportar avances únicamente en la reunión mensual.",
                    "D": "Mantiene el registro manual en paralelo durante varios meses para tener respaldo ante cualquier falla digital."
                }
            },
            19: {
                "enunciado": "Sobre la custodia de información estratégica, costos de flete, presupuestos y planes de expansión de la agencia:",
                "opciones": {
                    "A": "Comparto los costos de flete y presupuestos generales con los supervisores para generar mayor conciencia de ahorro.",
                    "B": "Jamás en toda mi vida he sentido la mínima curiosidad por proyectos o datos que no me competan.",
                    "C": "Custodio información operativa, costos, presupuestos y estrategias con estricto secreto profesional y lealtad.",
                    "D": "Guardo los planes estratégicos de la agencia en mi equipo portátil personal para revisarlos durante viajes."
                }
            },
            20: {
                "enunciado": "Se reportan fallas continuas en la planta eléctrica de emergencia y en el suministro de agua de la agencia:",
                "opciones": {
                    "A": "Contrata servicios correctivos puntuales cada vez que falla alguno de los equipos para no elevar el gasto fijo mensual.",
                    "B": "Asigna al personal de mantenimiento local la tarea de vigilar la planta mientras sede central aprueba un equipo nuevo.",
                    "C": "Gestiona mantenimientos preventivos y correctivos, asegura combustible auxiliar y garantiza operatividad ininterrumpida.",
                    "D": "Instala baterías UPS en las computadoras de facturación para cubrir cortes cortos sin invertir aún en la planta."
                }
            },
            21: {
                "enunciado": "Detecta que se están aprobando despachos a zonas de alto riesgo de seguridad vial sin aplicar protocolos de resguardo:",
                "opciones": {
                    "A": "Instruye a los choferes salir más temprano para cruzar esas zonas de día sin modificar las rutas actuales.",
                    "B": "Pide a Ventas restringir pedidos en esas zonas únicamente a clientes que puedan retirar directamente en planta.",
                    "C": "Deja la evaluación de seguridad en manos del Supervisor de Transporte por ser quien conoce mejor las carreteras.",
                    "D": "Revisa rutas críticas, coordina con Seguridad Patrimonial horarios seguros y rastreo GPS, protegiendo personal y carga."
                }
            },
            22: {
                "enunciado": "Gerencia General le pide formular el presupuesto operativo de la agencia para el próximo ejercicio fiscal:",
                "opciones": {
                    "A": "Toma el gasto real ejecutado este año y le suma el porcentaje de inflación proyectado a todas las partidas.",
                    "B": "Construye presupuesto base cero con líderes funcionales, proyecta necesidades reales de flota y almacén, y sustenta cada partida.",
                    "C": "Añade un colchón de seguridad del 15% adicional en mantenimiento y combustible para cubrir cualquier imprevisto.",
                    "D": "Pide al coordinador administrativo redactar el borrador contable y usted revisa únicamente los totales finales."
                }
            },
            23: {
                "enunciado": "Surge un choque entre Ventas (que exige despacho inmediato) y Calidad (que exige cuarentena de 24 horas a un lote recién llegado):",
                "opciones": {
                    "A": "Hace prevalecer calidad y norma, coordina con Ventas ajustar promesas de entrega y optimiza tiempos de liberación técnica.",
                    "B": "Autoriza despachar el 50% a los clientes más urgentes si el lote proviene de un proveedor confiable con historial limpio.",
                    "C": "Pide a Calidad realizar una inspección visual rápida en 2 horas para liberar el producto sin cumplir las 24 horas.",
                    "D": "Escala el conflicto a Gerencia General para que decidan si priorizan la meta de ventas del mes o el protocolo de calidad."
                }
            },
            24: {
                "enunciado": "Sobre su autocontrol emocional ante una crisis operativa severa o un accidente grave en instalaciones:",
                "opciones": {
                    "A": "Asumo el mando directo gritando instrucciones claras para movilizar rápido al personal ante la emergencia.",
                    "B": "He enfrentado incidentes severos, pero mantengo compostura, activo protocolos de emergencia y guío al equipo con serenidad.",
                    "C": "Poseo una templanza inalterable; absolutamente ninguna crisis, amenaza ni catástrofe ha alterado mi pulso jamás.",
                    "D": "Priorizo llamar de inmediato a los entes de emergencia y a Presidencia antes de intervenir directamente en el sitio."
                }
            },
            25: {
                "enunciado": "Un supervisor de almacén pide autorizar horas extras ficticias a unos operarios para compensarles un bono que no recibieron:",
                "opciones": {
                    "A": "Rechaza las horas extras ficticias, pero les otorga un día libre remunerado informalmente para compensar su esfuerzo.",
                    "B": "Aprueba las horas por única vez dado que el equipo efectivamente hizo un esfuerzo extraordinario durante el inventario.",
                    "C": "Le sugiere al supervisor programarles trabajo real un sábado para que puedan cobrar las horas extras de forma legal.",
                    "D": "Rechaza la solicitud, reafirma que nómina refleja tiempos reales y canaliza incentivos formalmente por Talento Humano."
                }
            },
            26: {
                "enunciado": "Los clientes retienen el 35% de las paletas de madera de la empresa, generando faltantes para cargar nuevos pedidos:",
                "opciones": {
                    "A": "Solicita presupuesto adicional para comprar un lote nuevo de paletas que compense el 35% retenido en calle.",
                    "B": "Diseña con Distribución y Ventas control estricto de canje paleta por paleta, audita clientes morosos y recupera activos.",
                    "C": "Instruye a los despachadores descargar los pedidos caja por caja sin dejar ninguna paleta en los comercios.",
                    "D": "Envía una circular a los clientes advirtiendo que se facturará el costo de cada paleta no devuelta en 15 días."
                }
            },
            27: {
                "enunciado": "Se programa una auditoría corporativa extraordinaria en su agencia que abarcará todo el fin de semana:",
                "opciones": {
                    "A": "Deja instrucciones detalladas el viernes y asigna turnos rotativos a sus supervisores para atender a los auditores.",
                    "B": "Planifica y lidera el soporte operativo, asegura acceso ordenado a información y coordina activamente a su equipo.",
                    "C": "Asiste el sábado en la mañana para dar la bienvenida y queda disponible por teléfono el resto del fin de semana.",
                    "D": "Solicita reprogramar la auditoría de lunes a viernes para no generar gastos de horas extras al personal."
                }
            },
            28: {
                "enunciado": "En indicadores financieros observa un incremento desmedido en el costo de flete por tonelada distribuida:",
                "opciones": {
                    "A": "Identifica baja densidad de carga y rutas subutilizadas, rediseña el plan dinámico maximizando estiba y baja el costo unitario.",
                    "B": "Negocia con los transportistas externos una rebaja lineal del 10% en sus tarifas actuales para contener el indicador.",
                    "C": "Propone fijar un monto mínimo de compra más alto para despachar gratis y así reducir la cantidad de viajes.",
                    "D": "Agrupa los despachos foráneos para salir solo dos veces por semana aunque aumente el tiempo de espera del cliente."
                }
            },
            29: {
                "enunciado": "En su relación con otros gerentes de agencia cuando otra sede gana el premio corporativo anual:",
                "opciones": {
                    "A": "Jamás en toda mi vida profesional he sentido el menor recelo o inconformidad cuando premian a otra agencia.",
                    "B": "A veces siento sana emulación o deseo de liderar resultados nacionales, enfocándome en excelencia y rentabilidad.",
                    "C": "Analizo si la otra agencia cuenta con flota más nueva o mejor ubicación geográfica antes de comparar indicadores.",
                    "D": "Me concentro estrictamente en superar mis metas locales sin comparar mi gestión con la de otras sedes."
                }
            },
            30: {
                "enunciado": "La Junta Directiva le encomienda un proyecto piloto reservado para evaluar la apertura de una sucursal vecina:",
                "opciones": {
                    "A": "Consulta discretamente con dos clientes mayoristas de esa zona para sondear potencial de ventas sin mencionar a la empresa.",
                    "B": "Delega el levantamiento de costos y rutas en sus supervisores de confianza sin revelarles el objetivo final.",
                    "C": "Ejecuta estudio de factibilidad con sigilo: analiza mercado, rutas, costos y leyes, y entrega informe reservado a Directiva.",
                    "D": "Recomienda contratar una consultora externa para garantizar objetividad y total confidencialidad en el estudio."
                }
            }
        }
    },

    # =========================================================================
    # 21. DESPACHADOR (CJS-DSP) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "21_DESPACHADOR": {
        "codigo": "CJS-DSP",
        "titulo": "EVALUACIÓN PSICOTÉCNICA SITUACIONAL EN DESPACHO, FLOTA Y LIDERAZGO DE RUTA",
        "instrucciones": "Lea con atención cada situación de distribución, manejo de flota y trato con clientes. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de actuar; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "Al chequear la carga antes de cerrar el camión nota que faltan 4 cajas de aceite facturadas para el primer cliente de la ruta:",
                "opciones": {
                    "A": "Sale a ruta para no perder la hora y avisa por WhatsApp al vendedor para que explique al cliente que se reponen mañana.",
                    "B": "Anota el faltante en la copia de la factura del chofer con visto bueno verbal del almacenista y arranca a repartir.",
                    "C": "Toma 4 cajas de aceite asignadas a un cliente del final de la ruta mientras Almacén resuelve el faltante en el transcurso del día.",
                    "D": "Frena la salida, notifica de inmediato a Almacén y Facturación, y no arranca hasta cargar el producto o ajustar la factura."
                }
            },
            2: {
                "enunciado": "A las 7:45 a.m. debe validar las condiciones del vehículo asignado llenando el check-list de Logística y Seguridad:",
                "opciones": {
                    "A": "Revisa niveles y cauchos a simple vista mientras calienta el motor y llena el check-list al llegar a la primera parada.",
                    "B": "Revisa minuciosamente aceite, agua, frenos, cauchos, luces, extintor y herramientas, asentando el estado real antes de arrancar.",
                    "C": "Verifica únicamente frenos y luces por ser lo más crítico y firma el resto del check-list si el camión rodó bien ayer.",
                    "D": "Pide al ayudante de despacho que revise niveles y cauchos mientras usted organiza las carpetas de facturas en cabina."
                }
            },
            3: {
                "enunciado": "En un supermercado clave el cliente rechaza 5 bultos porque llegaron aplastados y manchados por roce dentro del furgón:",
                "opciones": {
                    "A": "Mantiene calma, notifica en el acto a Administración y Ventas, asienta la devolución con firma/sello y resguarda el daño.",
                    "B": "Propone al cliente quedarse con los envases internos que estén sanos y devolver únicamente los rotos para reducir merma.",
                    "C": "Recibe los 5 bultos de vuelta sin anotar en la factura para evitar trámites y le promete traerle 5 nuevos mañana.",
                    "D": "Le pide al cliente firmar la factura completa y gestionar el reclamo por nota de crédito directamente con su vendedor."
                }
            },
            4: {
                "enunciado": "Respecto a su liderazgo de cuadrilla y autocontrol ante tráfico pesado, retrasos mecánicos o reclamos en calle:",
                "opciones": {
                    "A": "Cuando la ruta se retrasa mucho, acelero el ritmo de descarga y pido al ayudante evitar conversaciones con clientes.",
                    "B": "He sentido tensión ante retrasos mecánicos o reclamos en ruta, pero mantengo serenidad, servicio y coordinación.",
                    "C": "Jamás en toda mi vida laboral he sentido estrés, molestia ni cansancio manejando en carretera.",
                    "D": "Prefiero manejar rutas cortas locales donde hay menos imprevistos mecánicos y menor desgaste físico."
                }
            },
            5: {
                "enunciado": "Un cliente habitual le pide desviar el camión 15 km fuera de la ruta autorizada para descargar en un depósito familiar:",
                "opciones": {
                    "A": "Llama al asesor de ventas y, si él está de acuerdo, realiza el desvío para cuidar la relación comercial con el cliente.",
                    "B": "Acepta el desvío únicamente si el cliente le paga el costo del combustible adicional directamente en la estación.",
                    "C": "Le ofrece dejar la mercancía en la dirección de la factura y esperar 15 minutos a que el cliente traiga su propio vehículo.",
                    "D": "Explica con firmeza que la unidad solo cubre rutas autorizadas, niega el desvío y coordina entrega en la dirección fiscal."
                }
            },
            6: {
                "enunciado": "Debe coordinar el orden de carga y entrega de 16 clientes en una ruta mixta que combina pueblos foráneos y zona céntrica:",
                "opciones": {
                    "A": "Carga primero los pedidos más grandes al fondo por estabilidad aunque tenga que mover cajas en las primeras paradas.",
                    "B": "Ordena inteligentemente: estiba al fondo últimos clientes y adelante los primeros según itinerario vial, optimizando tiempo y combustible.",
                    "C": "Atiende primero la zona céntrica antes de que haya tráfico y deja los pueblos foráneos para la tarde aunque sea más lejos.",
                    "D": "Sigue exactamente el orden numérico correlativo de las facturas impresas para evitar confusiones al liquidar."
                }
            },
            7: {
                "enunciado": "Al regresar de la ruta a las 4:30 p.m. corresponde ejecutar el cierre operativo y liquidación en la empresa:",
                "opciones": {
                    "A": "Entrega facturas ordenadas y firmadas, rinde cuentas en Administración dentro del lapso normativo, descarga vacíos y reporta.",
                    "B": "Entrega el efectivo y las facturas en oficina hoy y deja la descarga del cartón de retorno para las 7:00 a.m. de mañana.",
                    "C": "Deja la carpeta en la ventanilla de liquidación sin esperar el conteo completo para poder retirarse puntual.",
                    "D": "Guarda las facturas de crédito en la cabina bajo llave para liquidarlas mañana junto a las de la nueva ruta."
                }
            },
            8: {
                "enunciado": "Son las 4:50 p.m. (sale a las 5:00 p.m.) y el último cliente de la ruta pide esperar 20 minutos mientras completa el efectivo:",
                "opciones": {
                    "A": "Espera con paciencia y sentido comercial, valida cierre con Ventas/Administración, asegura cobro exacto y regresa a liquidar.",
                    "B": "Le deja el pedido si paga al menos el 80% hoy y le firma un vale por el 20% restante para la próxima semana.",
                    "C": "Le explica que su horario culmina a las 5:00 p.m. y reprograma la entrega para la siguiente visita de la zona.",
                    "D": "Espera exactamente 10 minutos hasta las 5:00 p.m. y, si no llega el dinero, cierra el camión y se retira."
                }
            },
            9: {
                "enunciado": "Sobre el cuidado preventivo, mantenimiento e higiene del camión de carga asignado:",
                "opciones": {
                    "A": "Jamás en ninguno de mis empleos anteriores mi camión ha tenido una falla mecánica, pinchazo ni mancha de suciedad.",
                    "B": "Reporto las fallas mecánicas solo cuando afectan el rendimiento en carretera para no parar la unidad por detalles.",
                    "C": "Cuido la unidad con responsabilidad preventiva, mantengo cabina y furgón limpios y reporto al instante cualquier anomalía.",
                    "D": "Me enfoco en mantener el motor y frenos al día, dejando la limpieza estética del furgón para los fines de semana."
                }
            },
            10: {
                "enunciado": "Un comerciante le ofrece $50 en efectivo si le entrega 3 bultos de un producto que supuestamente sobró en el camión:",
                "opciones": {
                    "A": "Rechaza el dinero y le indica que si desea esos 3 bultos debe llamar a su vendedor para que le emitan factura.",
                    "B": "Revisa el conteo y, si efectivamente sobran, los devuelve a planta sin reportar el ofrecimiento del cliente para evitar roces.",
                    "C": "Le entrega los 3 bultos sin cobrar los $50 anotando el dato para que Facturación se los cargue mañana.",
                    "D": "Rechaza con total honestidad, notifica el sobrante a Almacén para retorno formal a inventario y reporta a Gerencia Comercial."
                }
            },
            11: {
                "enunciado": "Durante un recorrido por carretera con lluvia intensa y curvas pronunciadas de montaña:",
                "opciones": {
                    "A": "Mantiene la velocidad habitual del camión pero aumenta la atención en el volante para no retrasar el horario de entregas.",
                    "B": "Detiene el camión en el hombrillo a esperar que pase el aguacero aunque pierda una hora de la jornada.",
                    "C": "Modera velocidad a límites seguros, duplica distancia de frenado, usa luces en baja visibilidad y protege equipo y carga.",
                    "D": "Baja la velocidad solo en las curvas cerradas y acelera en las rectas para recuperar el tiempo perdido."
                }
            },
            12: {
                "enunciado": "Al entregar en un supermercado, el cliente ofrece pagar con cheque diferido a 30 días cuando la factura indica 'Contado Estricto':",
                "opciones": {
                    "A": "Recibe el cheque diferido si el cliente es habitual y tiene buen historial, avisando luego a Cobranzas.",
                    "B": "Contacta de inmediato a Ventas y Cobranzas para validar si hay aval formal; si no lo hay, exige pago de contado antes de bajar.",
                    "C": "Descarga la mitad del pedido contra el monto que el cliente tenga en efectivo hoy y devuelve el resto a planta.",
                    "D": "Rechaza el cheque sin llamar a oficina y retira el camión de inmediato para no perder tiempo en la ruta."
                }
            },
            13: {
                "enunciado": "En plena carretera, el indicador de presión de aceite cae a cero y suena la alarma en el tablero del camión:",
                "opciones": {
                    "A": "Se detiene de inmediato fuera de la vía, apaga el motor para no fundirlo, coloca triángulos y reporta a Logística y Seguridad.",
                    "B": "Reduce la velocidad al mínimo y rueda 2 kilómetros hasta la próxima estación de servicio para revisar el nivel de aceite.",
                    "C": "Detiene el camión con el motor encendido en mínimo mientras revisa si hay alguna fuga visible debajo del chasis.",
                    "D": "Apaga el motor 5 minutos y vuelve a encenderlo para verificar si se trata solo de una falla eléctrica del sensor."
                }
            },
            14: {
                "enunciado": "En su relación de liderazgo con ayudantes de despacho y compañeros de ruta en trabajos previos:",
                "opciones": {
                    "A": "He tenido diferencias con ayudantes sobre cómo descargar, resolviéndolas con diálogo respetuoso y dando el ejemplo.",
                    "B": "Cuando un ayudante no rinde al ritmo esperado, prefiero solicitar su cambio de unidad a Logística sin confrontarlo.",
                    "C": "Mantengo una relación estrictamente jerárquica donde yo conduzco y cobro mientras el ayudante hace toda la carga.",
                    "D": "En todas las empresas donde laboré tuve ayudantes de ruta absolutamente perfectos que jamás cometieron un error."
                }
            },
            15: {
                "enunciado": "Al descargar en un comercio, su ayudante tropieza y cae un fardo de azúcar rasgándose tres paquetes sobre la acera:",
                "opciones": {
                    "A": "Le indica al ayudante que debe asumir el costo de los tres paquetes rotos para que tenga mayor cuidado en adelante.",
                    "B": "Recoge los paquetes menos rotos, les coloca cinta adhesiva y consulta al cliente si los acepta con rebaja.",
                    "C": "Auxilia al ayudante, asume la responsabilidad del equipo con madurez, levanta no conformidad formal y notifica la avería.",
                    "D": "Reporta la avería en planta como daño ocurrido por un bache en la carretera para proteger al ayudante de un descuento."
                }
            },
            16: {
                "enunciado": "En un comercio tradicional el dueño no está y el encargado se niega a firmar o sellar la factura alegando no estar autorizado:",
                "opciones": {
                    "A": "Le deja el pedido si el encargado anota su nombre en un papel aparte y llama al dueño para avisarle.",
                    "B": "Llama al asesor de ventas y, si el asesor dice que es cliente de confianza, entrega la mercancía sin firma.",
                    "C": "Espera 30 minutos afuera del local a ver si llega el dueño antes de decidir si se lleva la carga.",
                    "D": "Explica que sin firma y cédula legible no puede soltar carga, contacta al vendedor para ubicar al dueño y resguarda el pedido."
                }
            },
            17: {
                "enunciado": "Al estibar la carga dentro del camión antes de salir a una ruta con carreteras irregulares:",
                "opciones": {
                    "A": "Distribuye el peso uniforme sobre ejes, coloca pesados en la base trabados, frágiles arriba y asegura con trincas.",
                    "B": "Coloca los pedidos más pesados cerca de la compuerta trasera para facilitar la bajada en las primeras paradas.",
                    "C": "Apila todas las cajas apretadas contra las paredes del furgón sin trincas asumiendo que el propio peso las sostiene.",
                    "D": "Deja que el personal de almacén estibe el camión a su criterio y usted revisa únicamente el conteo total."
                }
            },
            18: {
                "enunciado": "Respecto al control diario de consumo de combustible y kilometraje recorrido en su planilla de ruta:",
                "opciones": {
                    "A": "Anota el kilometraje aproximado al final de la semana sumando las distancias estándar de las rutas visitadas.",
                    "B": "Registra kilómetros exactos de salida y llegada, surtido con factura, controla rendimiento y reporta consumos anómalos.",
                    "C": "Entrega únicamente las facturas de la estación de servicio en Administración para que ellos calculen el consumo.",
                    "D": "Anota el kilometraje solo en rutas foráneas largas y omite el registro en recorridos urbanos cortos."
                }
            },
            19: {
                "enunciado": "Sobre la honradez y custodia del dinero en efectivo y cheques recaudados durante la ruta:",
                "opciones": {
                    "A": "Si surge un gasto urgente de peaje o vulcanizadora, tomo dinero del cobro y anexo la factura en la liquidación.",
                    "B": "Jamás en toda mi vida he sentido la mínima curiosidad por mirar dinero ajeno ni he tocado un centavo que no sea mío.",
                    "C": "Custodio cada factura, cheque y efectivo con absoluta pulcritud, entregando el 100% de los fondos el mismo día.",
                    "D": "Guardo el efectivo de la cobranza mezclado en mi billetera personal por seguridad y lo separo al llegar a la empresa."
                }
            },
            20: {
                "enunciado": "Un cliente foráneo reclama molesto asegurando que el vendedor le prometió un descuento que no aparece en la factura:",
                "opciones": {
                    "A": "Le indica que debe pagar el monto exacto impreso en la factura y resolver la diferencia luego con su vendedor.",
                    "B": "Aplica el descuento de palabra cobrando menos efectivo y anota en la factura que el vendedor debe aprobarlo.",
                    "C": "Escucha con empatía, muestra la factura oficial, contacta de inmediato al vendedor y Gerencia para aclarar y concilia entrega.",
                    "D": "Retira la carga sin bajarla para evitar problemas en liquidación y reporta el rechazo por diferencia de precio."
                }
            },
            21: {
                "enunciado": "Al maniobrar en una calle angosta y concurrida, el camión roza levemente el retrovisor de un carro estacionado:",
                "opciones": {
                    "A": "Verifica que el retrovisor no se rompió del todo y continúa la ruta para no generar un conflicto en la vía.",
                    "B": "Le deja una nota en el parabrisas con el teléfono de la empresa y continúa repartiendo para no atrasar clientes.",
                    "C": "Ofrece pagarle un monto rápido en efectivo al dueño si aparece, para evitar reportar el incidente en su expediente.",
                    "D": "Detiene la marcha en lugar seguro, evalúa el daño con respeto, levanta reporte formal y coordina con empresa y seguro."
                }
            },
            22: {
                "enunciado": "En una zona peatonal concurrida, su ayudante deja la compuerta trasera abierta mientras lleva dos cajas a un local a 30 metros:",
                "opciones": {
                    "A": "Vigila desde los retrovisores de la cabina sin bajarse para no interrumpir la entrega rápida.",
                    "B": "Corrige al ayudante con liderazgo formativo recordando cerrar en cada bajada y asume vigilancia de la unidad.",
                    "C": "Cierra la compuerta usted mismo en silencio y le comenta el descuido al llegar a la empresa al final del día.",
                    "D": "Le pide al ayudante que en esa zona cargue menos cajas por viaje para volver más rápido al camión."
                }
            },
            23: {
                "enunciado": "Al finalizar la última entrega foránea, quedan en el furgón plásticos, cartones rotos y zunchos de embalaje:",
                "opciones": {
                    "A": "Barre y ordena el furgón junto al ayudante, resguarda vacíos y cartón de retorno y deja el vehículo higiénico.",
                    "B": "Apila los residuos en una esquina del furgón para botarlos al llegar a la sede principal de la empresa.",
                    "C": "Deja los cartones sueltos en el furgón para que el turno nocturno de almacén los baje antes de cargar mañana.",
                    "D": "Pide al ayudante limpiar el furgón mientras usted revisa las cuentas de la cobranza en la cabina."
                }
            },
            24: {
                "enunciado": "Sobre el control emocional y tolerancia cuando el almacén se atrasa en entregarle la carga a primera hora:",
                "opciones": {
                    "A": "Presiono constantemente al Jefe de Almacén recordándole que el retraso me hará perder ventanas de entrega.",
                    "B": "He vivido demoras en andén, pero coordino con Almacén, optimizo revisando facturas y mantengo buena disposición.",
                    "C": "Poseo una serenidad inalterable; absolutamente ningún retraso de carga ni problema vial me ha molestado jamás.",
                    "D": "Me siento en la cabina a esperar tranquilamente sin involucrarme hasta que Almacén termine de montar todo."
                }
            },
            25: {
                "enunciado": "Un chofer de otra empresa le propone desviar 5 cajas de mercancía para venderlas afuera y repartir ganancias:",
                "opciones": {
                    "A": "Rechaza la propuesta y se aleja de esa persona sin reportarlo a la empresa por tratarse de alguien externo.",
                    "B": "Le responde en broma que la mercancía está muy vigilada por GPS para cortar la conversación sin fricción.",
                    "C": "Advierte a su ayudante que no hable con ese chofer, pero omite reportar el incidente a Seguridad.",
                    "D": "Rechaza con firmeza moral, recuerda que la carga está bajo su custodia legal y reporta a Seguridad y Logística."
                }
            },
            26: {
                "enunciado": "En ruta detecta una pequeña fuga en una manguera de aire que aún permite frenar y rodar con lentitud:",
                "opciones": {
                    "A": "Continúa a baja velocidad hasta terminar los 3 clientes restantes y lleva el camión al taller al regresar a planta.",
                    "B": "Se detiene en un taller autorizado, reporta a Mantenimiento, ejecuta reparación preventiva y reanuda ruta seguro.",
                    "C": "Coloca cinta aislante reforzada temporalmente para reducir la fuga y avanzar hasta el próximo pueblo.",
                    "D": "Llama al mecánico de la empresa para que le indique por teléfono si puede terminar el viaje así."
                }
            },
            27: {
                "enunciado": "Un derrumbe vial retrasa la ruta foránea dos horas, obligando a extender la jornada para completar entregas:",
                "opciones": {
                    "A": "Entrega solo a los clientes que cierren tarde y regresa a planta con los pedidos de los comercios que cierran a las 5:00 p.m.",
                    "B": "Asume la extensión con compromiso, coordina con Logística y clientes horarios de llegada y completa la distribución.",
                    "C": "Pide autorización a Logística para pernoctar en la zona y terminar las entregas mañana a primera hora.",
                    "D": "Regresa a la planta al cumplirse su horario normal informando causa de fuerza mayor por el derrumbe."
                }
            },
            28: {
                "enunciado": "Al culminar su turno diario y estacionar el camión en la sede principal:",
                "opciones": {
                    "A": "Estaciona en andén asignado, apaga motor, aplica freno, asegura compuertas con candado, entrega llaves y reporta finiquito.",
                    "B": "Estaciona en el patio, cierra compuertas y deja las llaves en la garita sin llenar el reporte si no hubo fallas.",
                    "C": "Deja la unidad estacionada con la compuerta sin candado para facilitar la carga nocturna del equipo de almacén.",
                    "D": "Entrega las llaves directamente al chofer del turno siguiente para agilizar el relevo sin pasar por garita."
                }
            },
            29: {
                "enunciado": "En su relación con otros despachadores cuando felicitan o premian a un compañero por cero mermas y puntualidad:",
                "opciones": {
                    "A": "Jamás en toda mi vida profesional he sentido la mínima envidia o disconformidad cuando felicitan a otro chofer.",
                    "B": "A veces siento sana emulación o deseo de destacar, enfocándome en cuidar mi vehículo, puntualidad y servicio.",
                    "C": "Considero que a veces ganan el premio quienes tienen rutas urbanas más cortas y con mejor pavimento.",
                    "D": "Me concentro estrictamente en cumplir mi ruta diaria sin comparar mi desempeño con el de otros choferes."
                }
            },
            30: {
                "enunciado": "Gerencia le pide acompañar en reserva la ruta de otro camión para auditar presuntas fallas en entrega de facturas a crédito:",
                "opciones": {
                    "A": "Pide a Gerencia asignar a alguien de Auditoría para no generar desconfianza entre los compañeros de transporte.",
                    "B": "Acompaña la ruta observando de manera general sin pedirle las carpetas al chofer para no incomodarlo.",
                    "C": "Ejecuta auditoría con reserva y rigor: verifica entregas físicas vs. facturas y acuses, y entrega informe reservado.",
                    "D": "Le comenta al chofer que lo acompaña por apoyo de seguridad vial y revisa únicamente las paradas principales."
                }
            }
        }
    },

    # =========================================================================
    # 22. MANTENIMIENTO Y LIMPIEZA INTEGRAL (CJS-MNL) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "22_MANTENIMIENTO_Y_LIMPIEZA": {
        "codigo": "CJS-MNL",
        "titulo": "EVALUACIÓN PSICOTÉCNICA SITUACIONAL EN MANTENIMIENTO Y LIMPIEZA INTEGRAL",
        "instrucciones": "Lea con atención cada situación laboral y de higiene en las instalaciones. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de proceder; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "Al limpiar la franja sanitaria entre la pared y la primera estiba del almacén principal, nota polvo y restos de cartón detrás de una paleta:",
                "opciones": {
                    "A": "Barre la franja de acceso visible y anota en su control que detrás de esa paleta requiere mover carga con montacargas.",
                    "B": "Utiliza implementos adecuados, despeja la franja sanitaria respetando distancia a pared, retira residuos y deja el perímetro libre.",
                    "C": "Pasa el coleto o cepillo por encima de la paleta sin moverla para no alterar el orden de los bultos almacenados.",
                    "D": "Reporta al Jefe de Almacén la acumulación detrás de esa paleta para que autorice moverla durante el inventario del fin de semana."
                }
            },
            2: {
                "enunciado": "Al ingresar a asear las oficinas administrativas encuentra escritorios con computadoras encendidas, monitores y documentos sobre la mesa:",
                "opciones": {
                    "A": "Limpia las superficies libres alrededor de los documentos y monitores, dejando la limpieza de teclados para cuando se apaguen.",
                    "B": "Desempolva con microfibra seca o ligeramente humedecida con producto apto, sin mover papeles ni tocar cables o equipos encendidos.",
                    "C": "Pasa un paño húmedo con limpiador multiuso suave sobre los escritorios y bordes del monitor sin acercarse a las conexiones.",
                    "D": "Espera a que los analistas salgan a almorzar para asear con mayor comodidad los escritorios que queden vacíos."
                }
            },
            3: {
                "enunciado": "A media mañana revisa los baños y nota que se agotaron papel higiénico, jabón y toallas, y el piso está mojado con riesgo de resbalón:",
                "opciones": {
                    "A": "Seca el piso de inmediato para eliminar el riesgo de caída y repone papel, jabón y toallas al terminar el recorrido de baños.",
                    "B": "Coloca aviso de piso mojado, seca el suelo, desinfecta lavamanos e inodoros y repone papel, jabón y toallas en dispensadores.",
                    "C": "Repone primero los insumos en dispensadores para evitar quejas de los usuarios y pasa la mopa seca al finalizar la ronda.",
                    "D": "Pide al personal usar el baño del otro piso durante 15 minutos mientras seca y desinfecta el área afectada."
                }
            },
            4: {
                "enunciado": "Respecto a su desempeño y ritmo durante jornadas extensas de limpieza profunda y faenas físicas:",
                "opciones": {
                    "A": "Cuando la jornada de limpieza es muy pesada, distribuyo las áreas de mayor esfuerzo en las primeras horas de la mañana.",
                    "B": "He sentido fatiga física o calor en jornadas exigentes, pero mantengo el ritmo, el aseo y el orden de las áreas.",
                    "C": "Jamás en toda mi vida he sentido pereza, cansancio ni he sudado durante una faena de limpieza pesada.",
                    "D": "Prefiero concentrarme en cumplir con excelencia mis áreas asignadas antes de tomar tareas adicionales imprevistas."
                }
            },
            5: {
                "enunciado": "En la zona de carga y montacargas se derrama aceite hidráulico mientras una gandola espera para ser cargada:",
                "opciones": {
                    "A": "Cubre el derrame con aserrín o arena absorbente de inmediato para evitar patinazos y limpia el residuo al pasar la gandola.",
                    "B": "Delimita la zona con señalización, aplica absorbente, recoge residuos contaminados y desengrasa dejando la superficie segura.",
                    "C": "Solicita al montacarguista evitar pasar por ese carril hasta que usted termine de secar y desengrasar el tramo.",
                    "D": "Aplica un desengrasante rápido y pasa el haragán para despejar el carril en pocos minutos y no retrasar la carga."
                }
            },
            6: {
                "enunciado": "Al preparar químicos para limpiar baños y pisos (cloro, desengrasante, desinfectante), su supervisor le recuerda el uso de EPP:",
                "opciones": {
                    "A": "Usa guantes de goma al manipular químicos concentrados y se los retira cuando solo va a enjuagar con agua limpia.",
                    "B": "Utiliza guantes de goma, calzado adecuado y dosifica los productos en las proporciones correctas protegiendo salud e instalaciones.",
                    "C": "Mantiene los guantes puestos en tareas de baños y desengrase, aunque a veces en pisos secos prefiere trabajar sin ellos.",
                    "D": "Prepara las diluciones con guantes y verifica en la etiqueta las proporciones recomendadas antes de mezclar cualquier producto."
                }
            },
            7: {
                "enunciado": "Al finalizar el aseo en cocina y comedor quedan platos en el fregadero y restos de comida sobre las mesas:",
                "opciones": {
                    "A": "Retira los restos de comida en bolsa cerrada, limpia las mesas y deja los platos en remojo en el fregadero para lavarlos luego.",
                    "B": "Lava y desinfecta fregadero, limpia mesones y equipos, retira sobras en bolsas selladas y deja el comedor higienizado.",
                    "C": "Limpia mesas y pisos del comedor y deja un aviso recordando a los trabajadores que deben lavar sus propios platos.",
                    "D": "Recoge las sobras y limpia las mesas de inmediato, dejando la higienización profunda del fregadero para el cierre final."
                }
            },
            8: {
                "enunciado": "Son las 5:45 p.m. (sale a las 6:00 p.m.) y en el pasillo principal de administración se rompe un termo de café manchando piso y pared:",
                "opciones": {
                    "A": "Asume la contingencia, coloca aviso de precaución, recoge vidrios y limpia la mancha dejando el pasillo pulcro antes de salir.",
                    "B": "Recoge los vidrios grandes y seca el charco principal a las 6:00 p.m., dejando el repaso de pared para mañana temprano.",
                    "C": "Coloca un cono o aviso sobre la mancha y avisa al vigilante nocturno para que limpie con calma al iniciar su guardia.",
                    "D": "Limpia el piso y la pared de inmediato y reporta el incidente al supervisor al día siguiente para reponer insumos."
                }
            },
            9: {
                "enunciado": "Sobre el control, cuidado y solicitud oportuna de insumos y herramientas de limpieza:",
                "opciones": {
                    "A": "Jamás en ninguno de mis empleos anteriores se me ha desgastado, roto o extraviado un coleto, cepillo o esponja.",
                    "B": "Solicito reposición de cloro, jabón o bolsas cuando queda apenas para uno o dos días de trabajo.",
                    "C": "Llevo control responsable de insumos, uso las cantidades justas sin desperdiciar y solicito reposición antes de agotarse.",
                    "D": "Adapto la limpieza con los insumos disponibles si algún producto se agota de imprevisto y aviso al supervisor."
                }
            },
            10: {
                "enunciado": "Un compañero le pide un galón de cloro y un paquete de papel higiénico del depósito de la empresa para su casa:",
                "opciones": {
                    "A": "Le explica que no puede entregar insumos sin autorización de la gerencia y le sugiere consultarlo con su jefe directo.",
                    "B": "Le comenta que el inventario es controlado y que solo puede darle un poco de producto suelto si hace falta en una emergencia.",
                    "C": "Le indica que el depósito permanece cerrado y que él mismo debe solicitar esos insumos a Administración.",
                    "D": "Rechaza la solicitud con firmeza, explica que son insumos de uso exclusivo de la empresa y mantiene el depósito bajo llave."
                }
            },
            11: {
                "enunciado": "Debe limpiar vidrios, ventanales altos y espejos en recepción y oficinas administrativas:",
                "opciones": {
                    "A": "Limpia los vidrios a su alcance con limpiavidrios y paño, y deja las partes más altas para cuando disponga de escalera segura.",
                    "B": "Usa limpiavidrios, paño sin pelusas o haragán, y emplea escalera tipo tijera estable respetando seguridad industrial.",
                    "C": "Utiliza una extensión telescópica desde el suelo para alcanzar los ventanales altos sin necesidad de subirse a escaleras.",
                    "D": "Limpia los espejos y vidrios bajos en la mañana y programa los ventanales altos en una jornada específica de altura."
                }
            },
            12: {
                "enunciado": "En la zona de picking del almacén hay restos de plástico elástico y zunchos que pueden enredarse en las ruedas de transpaletas:",
                "opciones": {
                    "A": "Retira los trozos más largos de plástico que se ven en el pasillo y deja el barrido del polvo para el cierre de jornada.",
                    "B": "Barre y despeja de inmediato la zona de preparación, embolsa plásticos en reciclaje y deja el paso libre de obstrucciones.",
                    "C": "Recoge los plásticos al terminar el turno de la mañana para no interrumpir el armado de pedidos en curso.",
                    "D": "Avisa al Jefe de Almacén que hay exceso de plástico en el pasillo para que instruya a los operarios a recogerlo."
                }
            },
            13: {
                "enunciado": "Al mover un mueble pesado en gerencia para limpiar el rodapié, tropieza sin querer con una lámpara y se quiebra la base:",
                "opciones": {
                    "A": "Notifica de inmediato el accidente a su jefe, recoge con cuidado los fragmentos y asume el hecho con honestidad.",
                    "B": "Apoya la lámpara contra la pared con cuidado para que no se caiga y avisa al supervisor al terminar el aseo de la oficina.",
                    "C": "Recoge los pedazos rotos para evitar accidentes y consulta con el asistente de gerencia cómo reportar el daño.",
                    "D": "Informa al jefe inmediato y pregunta si conviene llevar la base a un taller de soldadura o pegamento para recuperarla."
                }
            },
            14: {
                "enunciado": "En su relación con supervisores y jefes respecto a observaciones sobre la limpieza de sus áreas:",
                "opciones": {
                    "A": "He recibido observaciones sobre rincones que faltaron, pero acepté con humildad y repasé hasta dejarlo bien.",
                    "B": "Cuando un área queda sucia por alto tráfico de personal, explico el motivo y repaso lo que sea necesario.",
                    "C": "Prefiero que me indiquen el cronograma de áreas y me dejen organizar el orden de limpieza a mi criterio.",
                    "D": "En todos mis trabajos anteriores tuve supervisores absolutamente perfectos que jamás me encontraron una mota de polvo."
                }
            },
            15: {
                "enunciado": "Al sacar la basura al final de la tarde, nota que una bolsa negra se rompió y gotea líquidos en el pasillo:",
                "opciones": {
                    "A": "Coloca doble bolsa, traslada con cuidado al depósito externo, trapea de inmediato el líquido y desinfecta la zona.",
                    "B": "Coloca otra bolsa por encima para contener el goteo y limpia el rastro del pasillo al regresar del depósito externo.",
                    "C": "Pide apoyo a un compañero para cargar la bolsa completa sin que se termine de rasgar y luego limpia el derrame.",
                    "D": "Limpia primero el charco del pasillo con un trapo y luego lleva la bolsa rota al contenedor usando una bandeja."
                }
            },
            16: {
                "enunciado": "Tiene asignado abrir oficinas a las 7:45 a.m., encender luces, y al cierre apagar aires acondicionados, luces y asegurar accesos:",
                "opciones": {
                    "A": "Apaga luces y aires de las áreas ya desocupadas a las 5:45 p.m. y verifica el resto al cerrar definitivamente.",
                    "B": "Cumple puntualmente apertura y cierre, verifica equipos no operativos apagados, apaga luces y asegura puertas.",
                    "C": "Deja un aire acondicionado encendido en modo ventilación si hace mucho calor y apaga las luces y accesos al salir.",
                    "D": "Confirma con el vigilante de guardia que las puertas queden aseguradas antes de retirarse al final de la jornada."
                }
            },
            17: {
                "enunciado": "Al limpiar paredes y puertas de ventas observa manchas de grasa y huellas cerca de los interruptores eléctricos:",
                "opciones": {
                    "A": "Aplica agua jabonosa suave con esponja no abrasiva, limpia cuidando interruptores y seca dejando la pintura intacta.",
                    "B": "Limpia las manchas de grasa con desengrasante suave en un paño y evita pasar por el borde de los interruptores.",
                    "C": "Pide al área de mantenimiento bajar el breque de ese circuito antes de limpiar cerca de los interruptores.",
                    "D": "Limpia las huellas de las puertas y zócalos y consulta si los interruptores requieren un producto dieléctrico especial."
                }
            },
            18: {
                "enunciado": "Surge una fuga de agua imprevista en la tubería de un lavamanos que empieza a mojar el pasillo de administración:",
                "opciones": {
                    "A": "Cierra la llave de paso de inmediato, coloca aviso de precaución, retira el agua y reporta la avería al supervisor.",
                    "B": "Coloca un envase debajo de la fuga para contener el agua y avisa de inmediato a mantenimiento para que repare.",
                    "C": "Seca el agua que avanza hacia el pasillo para proteger las oficinas y notifica al supervisor la fuga en el baño.",
                    "D": "Cierra el paso de agua del baño completo y avisa al personal que usen el baño del área operativa temporalmente."
                }
            },
            19: {
                "enunciado": "Sobre la honradez al encontrar dinero en efectivo, celulares u objetos olvidados en escritorios o baños:",
                "opciones": {
                    "A": "Si veo un objeto o billete en un escritorio vacío, lo dejo a la vista sobre la mesa para que el dueño lo vea al volver.",
                    "B": "Jamás en toda mi vida he sentido la mínima curiosidad por mirar un objeto ajeno ni he tocado nada que no sea mío.",
                    "C": "Cuando hallo dinero, teléfonos u objetos olvidados, los entrego intactos de inmediato a Gerencia o a su dueño.",
                    "D": "Guardo el objeto hallado en un lugar seguro y pregunto discretamente en la oficina de quién es para devolverlo."
                }
            },
            20: {
                "enunciado": "En limpieza profunda del almacén debe mover estanterías bajas y tarimas vacías para barrer el polvo acumulado:",
                "opciones": {
                    "A": "Mueve primero las tarimas vacías hacia un lado, barre toda la zona y las devuelve a su lugar al terminar.",
                    "B": "Mueve tarimas y mobiliario con postura ergonómica (espalda recta y rodillas flexionadas), barre, desinfecta y ordena.",
                    "C": "Pide ayuda a un compañero de almacén para mover las tarimas más pesadas y evitar esfuerzos bruscos en la espalda.",
                    "D": "Barre el área accesible y coordina con el Jefe de Almacén el mejor momento para mover las estanterías cargadas."
                }
            },
            21: {
                "enunciado": "Al llenar el reporte diario de tareas (baños, oficinas, comedor, almacén), no alcanzó a limpiar los vidrios del pasillo central:",
                "opciones": {
                    "A": "Registra con honestidad las áreas completadas, anota los vidrios pendientes y los prioriza a primera hora mañana.",
                    "B": "Limpia al menos la mitad de los vidrios del pasillo antes de salir para avanzar la tarea y anota el resto para mañana.",
                    "C": "Informa verbalmente al supervisor que faltaron los vidrios por falta de tiempo y los limpia al iniciar el día siguiente.",
                    "D": "Anota la tarea en el reporte y pregunta al supervisor si prefiere que la haga hoy extendiendo 15 minutos o mañana."
                }
            },
            22: {
                "enunciado": "En el comedor de la empresa el microondas tiene salpicaduras de comida y mal olor por falta de limpieza de usuarios:",
                "opciones": {
                    "A": "Limpia y desinfecta interior y exterior con producto apto para uso alimentario, elimina olores y deja el equipo listo.",
                    "B": "Pasa un paño húmedo con jabón neutro por dentro y por fuera y deja la puerta entreabierta para ventilar el olor.",
                    "C": "Limpia las salpicaduras de inmediato y deja un recordatorio amable en el comedor para que tapen los envases al calentar.",
                    "D": "Usa bicarbonato o vinagre suave para quitar el olor y desinfecta el plato giratorio antes de volver a conectarlo."
                }
            },
            23: {
                "enunciado": "Le piden apoyar en el traslado de mesas y archivadores vacíos por remodelación de un departamento:",
                "opciones": {
                    "A": "Colabora con el equipo, mueve el mobiliario con precaución cuidando paredes y pisos y deja las áreas limpias.",
                    "B": "Apoya moviendo las piezas livianas y sillas mientras el personal de mantenimiento maneja los archivadores más pesados.",
                    "C": "Pregunta al supervisor si el traslado tiene prioridad sobre su ruta regular de aseo antes de iniciar el movimiento.",
                    "D": "Coloca protectores en las patas de los muebles para no rayar el piso y traslada todo con cuidado junto al equipo."
                }
            },
            24: {
                "enunciado": "Sobre su autocontrol emocional cuando alguien pisa el piso recién trapeado o genera un derrame justo al terminar:",
                "opciones": {
                    "A": "Le indico con tono serio que el piso está recién trapeado para que tenga precaución al caminar.",
                    "B": "He sentido fastidio ante descuidos así, pero comprendo la dinámica, mantengo educación y repaso con cortesía.",
                    "C": "Poseo una paz interior perfecta; absolutamente ninguna falta de respeto ni descuido ajeno me ha molestado jamás.",
                    "D": "Prefiero esperar unos minutos a que el tráfico de personas disminuya antes de repasar la zona afectada."
                }
            },
            25: {
                "enunciado": "Un proveedor de insumos de limpieza le ofrece envases diluidos con agua a cambio de compartir parte del pago de la factura:",
                "opciones": {
                    "A": "Rechaza el ofrecimiento y notifica a Compras que la calidad de los envases del proveedor no es confiable.",
                    "B": "Le dice que usted no firma recepciones de productos adulterados y le pide retirarse de las instalaciones.",
                    "C": "Revisa el producto y, al notar que está diluido, lo rechaza en recepción y avisa a su supervisor directo.",
                    "D": "Rechaza rotundamente la propuesta, defiende la calidad de insumos y seguridad, y reporta el fraude a Administración."
                }
            },
            26: {
                "enunciado": "Al asear los baños detecta una fuga constante en el tanque de un inodoro que desperdicia agua todo el día:",
                "opciones": {
                    "A": "Reporta la falla en el formato de mantenimiento preventivo a su jefe y cierra la llave de paso si el bote es abundante.",
                    "B": "Cierra la llave de paso de ese inodoro al finalizar la jornada para evitar desperdicio nocturno y avisa al supervisor.",
                    "C": "Revisa si es solo la boya o el sello y avisa a mantenimiento para que reparen cuando tengan disponibilidad.",
                    "D": "Avisa verbalmente al jefe de mantenimiento al terminar su ronda de baños para que programe la reparación."
                }
            },
            27: {
                "enunciado": "Debe extender la jornada 45 minutos para apoyar en limpieza y desinfección profunda del almacén antes de inspección sanitaria:",
                "opciones": {
                    "A": "Asume la extensión con compromiso, apoya en lavado y desinfección de pisos y paredes, y deja el área en óptimas condiciones.",
                    "B": "Apoya durante los primeros 30 minutos adicionales avanzando las zonas críticas y coordina el cierre con el equipo.",
                    "C": "Pregunta al supervisor qué áreas exactas deben priorizarse antes de la inspección para enfocar el esfuerzo extra.",
                    "D": "Cumple la extensión acordada y deja los implementos listos para que el turno siguiente continúe si hace falta."
                }
            },
            28: {
                "enunciado": "Al terminar la jornada diaria, los implementos (mopas, tobos, escobas, cepillos y bayetas) quedaron usados:",
                "opciones": {
                    "A": "Lava, escurre y desinfecta mopas y bayetas, enjuaga tobos, cuelga escobas y deja el cuarto de limpieza pulcro y ventilado.",
                    "B": "Enjuaga los tobos, escurre las mopas y las deja colgadas para que sequen durante la noche antes de guardarlas.",
                    "C": "Lava los implementos de baños por separado de los de cocina y oficinas para evitar contaminación cruzada.",
                    "D": "Deja las mopas escurridas en el cuarto de aseo y realiza el lavado profundo con desinfectante cada fin de semana."
                }
            },
            29: {
                "enunciado": "En su relación con otros compañeros de servicios generales cuando felicitan a alguien por su desempeño:",
                "opciones": {
                    "A": "Jamás en toda mi vida he sentido la mínima envidia, recelo ni inconformidad cuando felicitan a otro trabajador.",
                    "B": "A veces siento sana emulación o deseo de reconocimiento, enfocándome en mantener mis áreas limpias e higiénicas.",
                    "C": "Considero que el trabajo de limpieza suele ser menos visible que otras áreas operativas hasta que hay una inspección.",
                    "D": "Me concentro estrictamente en hacer bien mi aseo diario sin comparar mi desempeño con el de otros."
                }
            },
            30: {
                "enunciado": "Gerencia le pide revisar discretamente papeleras y casilleros de un área común ante sospechas de desvío de herramientas:",
                "opciones": {
                    "A": "Realiza la limpieza e inspección con reserva y discreción profesional, reportando cualquier hallazgo en privado a Gerencia.",
                    "B": "Informa al supervisor directo que hará la revisión rutinaria del área y anota cualquier objeto inusual en su reporte.",
                    "C": "Solicita a Gerencia que un supervisor lo acompañe al revisar casilleros para mantener total respaldo ante reclamos.",
                    "D": "Revisa las papeleras durante el aseo habitual y entrega cualquier objeto sospechoso a Seguridad o Gerencia."
                }
            }
        }
    },

    # =========================================================================
    # 23. MERCADERISTA / PROMOCIÓN Y GESTIÓN COMERCIAL (CJS-MPR) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "23_MERCADERISTA": {
        "codigo": "CJS-MPR",
        "titulo": "EVALUACIÓN PSICOTÉCNICA SITUACIONAL EN PROMOCIÓN Y GESTIÓN COMERCIAL",
        "instrucciones": "Lea con atención cada situación laboral en el punto de venta. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de actuar; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "En un supermercado vitrina nota que la nevera o exhibidor exclusivo de la empresa está lleno de productos de la competencia:",
                "opciones": {
                    "A": "Toma fotos del exhibidor ocupado, habla con el encargado para pedir espacio y reporta la novedad al supervisor de ventas.",
                    "B": "Dialoga con el gerente recordando el comodato, retira con cuidado el producto ajeno, limpia y llena con su portafolio.",
                    "C": "Acomoda los productos de su marca en los espacios libres y en la fila delantera para ganar visibilidad sin mover los ajenos.",
                    "D": "Solicita al gerente de tienda que reubique los productos de la competencia antes de que usted reponga la nevera."
                }
            },
            2: {
                "enunciado": "En un comercio de alto tráfico, el vendedor de la ruta le pide apoyo tomando un pedido de emergencia y cobrando en efectivo al cliente:",
                "opciones": {
                    "A": "Toma el pedido sugerido y lo envía al vendedor para que sea él quien cobre y emita el recibo correspondiente.",
                    "B": "Apoya la gestión: toma el pedido, recibe el cobro con recibo oficial, entrega el dinero intacto a liquidación y avisa al asesor.",
                    "C": "Recibe el dinero en efectivo si el cliente exige pagar de una vez y se lo entrega al vendedor al final de la tarde.",
                    "D": "Le indica al vendedor que le dé el teléfono del cliente para coordinar el pedido por llamada mientras el vendedor cobra."
                }
            },
            3: {
                "enunciado": "Al entregar el balance mensual de material POP (afiches, cenefas, habladores), el supervisor pide el inventario y soporte de uso:",
                "opciones": {
                    "A": "Presenta planillas firmadas por clientes vitrina, fotos de instalación en punto de venta y el sobrante físico en orden.",
                    "B": "Entrega el conteo de material instalado por tienda junto con el inventario físico restante en su bolso de trabajo.",
                    "C": "Muestra las fotografías tomadas en cada comercio y detalla en una hoja qué material se colocó y cuál se agotó.",
                    "D": "Presenta el balance del material entregado y explica qué piezas no se instalaron por falta de espacio en los locales."
                }
            },
            4: {
                "enunciado": "Respecto a su desempeño y actitud durante largas caminatas, calor y visitas continuas en la calle:",
                "opciones": {
                    "A": "En jornadas de mucho calor organizo primero los locales más cercanos entre sí para optimizar el desplazamiento.",
                    "B": "He sentido fatiga por caminatas y calor en ruta, pero mantengo energía, buena imagen y atención esmerada.",
                    "C": "Jamás en toda mi vida laboral he sentido cansancio físico, desánimo ni molestia al realizar trabajo en la calle.",
                    "D": "Hago pausas cortas en sombra entre tiendas grandes para mantener la presentación personal durante toda la tarde."
                }
            },
            5: {
                "enunciado": "En la reunión semanal de ventas, Gerencia le pide dar una charla de 15 minutos sobre exhibición y defensa de espacio en anaquel:",
                "opciones": {
                    "A": "Presenta ejemplos prácticos de cómo negociar frentes y exhibiciones con los encargados al momento de levantar el pedido.",
                    "B": "Prepara ejemplos visuales con fotos reales de calle, explica impacto visual y zonas calientes, y capacita con entusiasmo.",
                    "C": "Comparte los errores más comunes que ha visto en los anaqueles de la zona y da recomendaciones rápidas para corregirlos.",
                    "D": "Muestra cómo combinar material POP con promociones vigentes para ayudar a los vendedores a cerrar más ventas."
                }
            },
            6: {
                "enunciado": "El encargado de un punto de venta estratégico rechaza la nueva promoción diciendo que los clientes no conocen el producto:",
                "opciones": {
                    "A": "Le propone iniciar con una exhibición pequeña y una promoción de entrada para probar la reacción de los compradores.",
                    "B": "Explica con paciencia beneficios de la promoción y rotación, instala material POP llamativo y ofrece degustación en mostrador.",
                    "C": "Le deja folletos informativos y le sugiere consultar con el asesor de ventas qué producto similar rota más en la zona.",
                    "D": "Le muestra el historial de rotación de esa marca en otros comercios similares para respaldar el potencial de venta."
                }
            },
            7: {
                "enunciado": "Al auditar activos comerciales en ruta, descubre que un exhibidor entregado en comodato fue llevado por el cliente a su casa:",
                "opciones": {
                    "A": "Le indica al cliente que el exhibidor debe permanecer en el comercio y le pide devolverlo en la próxima visita.",
                    "B": "Levanta minuta formal de desvío del activo, dialoga sobre la cláusula de comodato y reporta de inmediato a Gerencia de Ventas.",
                    "C": "Toma nota de la situación y avisa al supervisor de ventas para que él gestione el retiro del exhibidor con el dueño.",
                    "D": "Consulta con el vendedor si el cliente acordó algún arreglo especial antes de levantar una observación formal."
                }
            },
            8: {
                "enunciado": "Son las 5:45 p.m. (sale a las 6:00 p.m.) y en un supermercado vitrina hay una actividad nocturna que requiere reforzar exhibición:",
                "opciones": {
                    "A": "Asume la extensión horaria con flexibilidad y compromiso, refuerza la exhibición con POP y asegura presencia de marca.",
                    "B": "Deja la exhibición y el material POP listos a las 6:00 p.m. para el arranque del evento y avisa al supervisor.",
                    "C": "Acomoda los productos líderes al frente antes de retirarse y coordina con el promotor de turno si hay relevo nocturno.",
                    "D": "Consulta con el gerente de la tienda si requiere algún ajuste adicional antes de culminar su horario de trabajo."
                }
            },
            9: {
                "enunciado": "Sobre la puntualidad y el cumplimiento del cronograma de visitas en el maestro de clientes:",
                "opciones": {
                    "A": "Jamás en ninguno de mis empleos anteriores he llegado un segundo tarde ni me he saltado un cliente por lluvias.",
                    "B": "Si una lluvia fuerte impide avanzar en una zona abierta, reorganizo las visitas hacia locales techados y reporto.",
                    "C": "Cumplo con disciplina el cronograma de visitas, notificando con anticipación y transparencia cualquier eventualidad.",
                    "D": "Priorizo cumplir el 100% de los puntos vitrina en su horario exacto y reprogramo locales menores si hay retrasos viales."
                }
            },
            10: {
                "enunciado": "El encargado de un supermercado pide dos cajas de material publicitario (gorras, camisas, bolígrafos) para su familia a cambio de cabecera:",
                "opciones": {
                    "A": "Le ofrece darle un par de gorras o bolígrafos de cortesía y gestiona la cabecera de góndola por rotación de marca.",
                    "B": "Explica con firmeza y educación que el material está auditado para eventos y clientes, y negocia exhibición por rotación.",
                    "C": "Le indica que el material promocional está controlado por supervisión y que no puede entregarlo para uso particular.",
                    "D": "Consulta con su supervisor si puede entregarle un pequeño lote promocional a cambio de asegurar la cabecera."
                }
            },
            11: {
                "enunciado": "Nota que los productos de la marca están en zona fría (abajo y sin luz) y los clientes pasan de largo sin detenerse:",
                "opciones": {
                    "A": "Coloca habladores y cenefas más llamativas en ese mismo nivel inferior para intentar atraer la atención visual.",
                    "B": "Negocia con el jefe de sala reubicar a altura de ojos y manos, mejora visibilidad y coloca habladores de impacto.",
                    "C": "Solicita al encargado de pasillo si puede subir al menos las referencias de mayor rotación a un estante intermedio.",
                    "D": "Toma evidencia del espacio asignado y propone en su reporte semanal reubicar la marca en una mejor posición."
                }
            },
            12: {
                "enunciado": "Un vendedor tiene dificultades para colocar una línea nueva en su ruta porque no domina los argumentos de mercadeo:",
                "opciones": {
                    "A": "Le entrega una ficha resumida con los beneficios clave, margen y sugerencia de exhibición para que la use en sus visitas.",
                    "B": "Lo acompaña en visitas clave, modela cómo presentar beneficios, margen y material POP, reforzando la sinergia.",
                    "C": "Le muestra en un punto de venta cómo queda exhibida la línea nueva para que vea su atractivo visual ante el cliente.",
                    "D": "Le sugiere pedir apoyo a su supervisor de ventas para practicar el discurso de cierre antes de la próxima ronda."
                }
            },
            13: {
                "enunciado": "En un punto de venta vitrina detecta que varios empaques tienen polvo acumulado y manchas de humedad en la base:",
                "opciones": {
                    "A": "Retira los productos, limpia y seca a fondo el estante, higieniza cada empaque y asegura calidad y pulcritud visual.",
                    "B": "Limpia los empaques y el estante y aparta los que tengan humedad severa para que el vendedor revise si aplica cambio.",
                    "C": "Limpia con paño seco los empaques polvorientos y reacomoda las cajas para que la exhibición luzca ordenada.",
                    "D": "Avisa al encargado de la tienda sobre la humedad del estante para evitar que siga dañando los empaques."
                }
            },
            14: {
                "enunciado": "En su relación con las pautas de exhibición y mercadeo bajadas por la Gerencia de Ventas:",
                "opciones": {
                    "A": "He tenido debates técnicos sobre la practicidad de ciertos materiales, aportando sugerencias y acatando la pauta final.",
                    "B": "Cuando un material POP no encaja bien en el mueble del cliente, lo adapto con criterio para lograr mejor exhibición.",
                    "C": "Prefiero seguir las pautas de exhibición al pie de la letra para mantener uniformidad en toda la zona.",
                    "D": "En todas las empresas donde laboré tuve gerentes de ventas absolutamente perfectos y libres de errores."
                }
            },
            15: {
                "enunciado": "Un cliente clave del maestro reclama molesto porque su vendedor de ruta no le ha tomado el pedido semanal:",
                "opciones": {
                    "A": "Escucha con empatía, anota el pedido exacto, informa ofertas vigentes, canaliza con el asesor y supervisa facturación.",
                    "B": "Llama en ese momento al asesor de ventas para que hable directamente con el cliente y le tome el pedido.",
                    "C": "Anota el pedido sugerido del cliente y se lo envía al supervisor de ventas para que lo asigne de inmediato.",
                    "D": "Agradece el reclamo, explica que la ruta del vendedor a veces se altera y asegura que lo visitarán en el día."
                }
            },
            16: {
                "enunciado": "Le entregan un exhibidor de pie de alto valor para instalarlo en un supermercado vitrina de mucho tráfico:",
                "opciones": {
                    "A": "Lo arma en el punto de mayor tráfico, toma foto de la exhibición lista y envía el reporte al supervisor el mismo día.",
                    "B": "Realiza el armado técnico, lo ubica en zona de alto tráfico, levanta acta de comodato firmada y toma foto de respaldo.",
                    "C": "Coordina primero con el gerente de tienda el espacio exacto, lo arma y solicita que firmen el control de entrega.",
                    "D": "Instala el exhibidor en el pasillo principal y pide al vendedor que haga firmar el comodato en su próxima visita."
                }
            },
            17: {
                "enunciado": "Debe exhibir una marca líder de alimentos, pero el espacio físico del anaquel asignado es bastante estrecho:",
                "opciones": {
                    "A": "Optimiza el espacio vertical usando bandejas escalonadas, maximiza el frente de rotación y coloca cabezales visibles.",
                    "B": "Coloca los productos de mayor rotación al frente y deja los de menor salida apilados detrás para aprovechar el ancho.",
                    "C": "Solicita al encargado de sala ampliar unos centímetros el espacio asignado dado el buen movimiento de la marca.",
                    "D": "Exhibe las referencias principales en el anaquel estrecho y solicita un pequeño espacio auxiliar para el resto."
                }
            },
            18: {
                "enunciado": "En un supermercado concurrido, un cliente tropieza sin querer con una exhibición y derrama varios empaques en el piso:",
                "opciones": {
                    "A": "Mantiene la calma, auxilia al cliente verificando que esté bien, aísla el área, limpia y rearma con mayor estabilidad.",
                    "B": "Ayuda al cliente a levantarse, recoge los productos del suelo y reacomoda la exhibición con base más ancha.",
                    "C": "Verifica que el cliente no se haya golpeado y avisa al personal de limpieza de la tienda para recoger el derrame.",
                    "D": "Revisa cuáles productos se dañaron para apartarlos y rearma el resto de la exhibición de forma más segura."
                }
            },
            19: {
                "enunciado": "Sobre la entrega de premios promocionales, muestras y material de degustación en el punto de venta:",
                "opciones": {
                    "A": "Entrego muestras y material promocional a los clientes que cumplen la mecánica y reservo el resto para próximas visitas.",
                    "B": "Jamás en toda mi vida he sentido la mínima tentación de tomar un caramelo ni un folleto que no me pertenezca.",
                    "C": "Administro y entrego premios y material promocional estrictamente a quienes cumplen la mecánica en punto de venta.",
                    "D": "Reparto el material disponible según el volumen de compra del comercio para premiar a los que más mueven la marca."
                }
            },
            20: {
                "enunciado": "Detecta que varios comercios tradicionales de la zona no conocen el catálogo de lanzamientos nuevos de la distribuidora:",
                "opciones": {
                    "A": "Diseña ruta de divulgación: visita clientes, presenta catálogo con muestras, explica promos y conecta con el vendedor.",
                    "B": "Entrega el catálogo nuevo a los encargados y les comenta qué productos están teniendo mayor salida en otras tiendas.",
                    "C": "Envía el catálogo digital por WhatsApp a los clientes que tienen contacto directo y lleva físicos a las visitas clave.",
                    "D": "Informa al vendedor qué clientes no conocen los lanzamientos para que él presente el catálogo en su próxima visita."
                }
            },
            21: {
                "enunciado": "Al enviar fotos de ejecución en puntos de venta, el teléfono está lento para subir las imágenes por baja señal:",
                "opciones": {
                    "A": "Guarda las fotos con geolocalización activa, envía al cierre con red estable y notifica la novedad técnica al supervisor.",
                    "B": "Envía primero las fotos de las tiendas vitrina más importantes y deja las demás para subirlas al llegar a casa.",
                    "C": "Comprime las imágenes para que suban más rápido durante la ruta y envía el reporte al completar el recorrido.",
                    "D": "Anota las visitas realizadas en su libreta y sube todas las fotografías juntas al conectarse a wifi en la tarde."
                }
            },
            22: {
                "enunciado": "El dueño de un supermercado vitrina propone poner un afiche gigante en su fachada si la empresa le pinta el local:",
                "opciones": {
                    "A": "Escucha la propuesta, toma medidas y fotos de la fachada y eleva la oportunidad a Ventas y Mercadeo para evaluación.",
                    "B": "Le indica que no tiene facultad para prometer pintura de locales y le sugiere conversar directamente con el Gerente de Ventas.",
                    "C": "Evalúa si el tráfico de la fachada justifica la inversión y comenta la idea en la reunión semanal de equipo.",
                    "D": "Le propone al dueño colocar primero un material promocional interno de gran formato mientras se evalúa la fachada."
                }
            },
            23: {
                "enunciado": "Al terminar la exhibición en un punto clave, le sobran cenefas y habladores en perfecto estado:",
                "opciones": {
                    "A": "Los clasifica, guarda en su bolso protegidos del polvo y humedad para usarlos en los siguientes clientes vitrina.",
                    "B": "Los enrolla con cuidado y los guarda en su maletín para reutilizarlos en comercios que necesiten reposición visual.",
                    "C": "Los lleva de vuelta al depósito de mercadeo al final de la jornada para mantener el inventario de bolso ordenado.",
                    "D": "Los guarda en su carpeta de trabajo y verifica cuáles piezas sirven para el siguiente supermercado del itinerario."
                }
            },
            24: {
                "enunciado": "Sobre su tolerancia ante la negativa de comerciantes cerrados a permitir exhibiciones o material POP:",
                "opciones": {
                    "A": "Mantengo la cordialidad y les pido que evalúen la propuesta para la próxima visita cuando haya nueva rotación.",
                    "B": "He recibido negativas de comerciantes, pero mantengo serenidad, sonrisa comercial e insisto en futuras visitas con valor.",
                    "C": "Poseo una paciencia inalterable; absolutamente ningún rechazo comercial ni actitud grosera me ha afectado jamás.",
                    "D": "Busco otra ubicación alternativa dentro del mismo local o en otro comercio cercano para no perder el tiempo del día."
                }
            },
            25: {
                "enunciado": "Un promotor de otra marca le pide ceder un espacio en el exhibidor propio de su empresa a cambio de compartir bonos:",
                "opciones": {
                    "A": "Rechaza la propuesta de inmediato, defiende la exclusividad del activo y recuerda que los espacios están blindados por contrato.",
                    "B": "Le indica que el exhibidor es de uso exclusivo de su empresa y que no puede ceder espacios sin autorización gerencial.",
                    "C": "Le responde que cualquier acuerdo de exhibición debe tratarlo directamente con el gerente del supermercado.",
                    "D": "Rechaza el ofrecimiento y notifica a su supervisor que un promotor externo intentó ocupar el exhibidor de la marca."
                }
            },
            26: {
                "enunciado": "En el piso de venta nota que los habladores de precio de su producto están desactualizados y muestran un monto mayor al de oferta:",
                "opciones": {
                    "A": "Pide con amabilidad al personal de precios actualizar el hablador oficial, coloca POP de oferta y asegura visibilidad.",
                    "B": "Coloca un hablador promocional visible junto al precio actual y avisa al encargado de sala para que actualicen el cartel.",
                    "C": "Informa al jefe de pasillo sobre la diferencia de precio para que corrijan el etiquetado antes de que suba el flujo de clientes.",
                    "D": "Toma foto de la discrepancia de precios para reportarla y solicita al encargado de tienda actualizar el marcador."
                }
            },
            27: {
                "enunciado": "En temporada alta (navidad o aniversario), se requiere ajustar horarios de visita para apoyar los puntos vitrina:",
                "opciones": {
                    "A": "Asume el requerimiento con flexibilidad y compromiso, coordina plan de apoyo en piso y asegura abastecimiento visual.",
                    "B": "Adapta su horario de visitas priorizando las tiendas de mayor volumen durante las horas pico de la temporada.",
                    "C": "Coordina con su supervisor los días específicos de refuerzo extendido para mantener el rendimiento durante toda la campaña.",
                    "D": "Cumple el ajuste de horario solicitado enfocándose en mantener los exhibidores llenos y bien señalizados."
                }
            },
            28: {
                "enunciado": "Debe presentar el informe mensual de mercadeo y activos comerciales a la Gerencia de Ventas:",
                "opciones": {
                    "A": "Consolida cobertura de tiendas, balance de POP instalado, censo de exhibidores en calle, fotos y sugerencias de ventas.",
                    "B": "Presenta el resumen de tiendas visitadas, fotos de las mejores exhibiciones y el estado de los exhibidores asignados.",
                    "C": "Envía el reporte de material POP utilizado y un listado de las incidencias encontradas en los puntos de venta.",
                    "D": "Estructura el informe con cobertura, activos instalados y observaciones clave sobre la competencia en góndola."
                }
            },
            29: {
                "enunciado": "En su relación con otros promotores y vendedores cuando felicitan a alguien por su ejecución en calle:",
                "opciones": {
                    "A": "Jamás en toda mi vida profesional he sentido la mínima envidia, recelo ni inconformidad por logros de otros.",
                    "B": "A veces siento sana emulación o deseo de destacar, enfocándome en que mis puntos vitrina tengan alta rotación e imagen.",
                    "C": "Considero que a veces se nota más el resultado de los vendedores que el trabajo de exhibición y orden en góndola.",
                    "D": "Me concentro estrictamente en la calidad de mis exhibiciones sin comparar mi reconocimiento con el de otros."
                }
            },
            30: {
                "enunciado": "Gerencia le pide realizar una verificación reservada en varios supermercados sobre mal uso de neveras y exhibidores propios:",
                "opciones": {
                    "A": "Ejecuta verificación con discreción y rigor: toma fotos del estado, constata exclusividad y reporta directamente a Gerencia.",
                    "B": "Visita las tiendas indicadas como parte de su recorrido habitual y envía un reporte privado a Gerencia con las fotos.",
                    "C": "Verifica el uso de las neveras y exhibidores en esos locales y consulta con el supervisor antes de enviar el informe final.",
                    "D": "Revisa los equipos en los supermercados asignados y anota el detalle de cada local en un informe confidencial."
                }
            }
        }
    },

    # =========================================================================
    # 24. OPERADOR DE MONTACARGAS (CJS-MTC) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "24_OPERADOR_DE_MONTACARGAS": {
        "codigo": "CJS-MTC",
        "titulo": "EVALUACIÓN PSICOTÉCNICA SITUACIONAL EN OPERACIÓN DE MONTACARGAS Y SEGURIDAD",
        "instrucciones": "Lea con atención cada situación laboral y de maniobra operativa. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de proceder; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "Al encender el montacargas a primera hora nota que el pedal de freno baja hasta el fondo y tiene poca presión hidráulica:",
                "opciones": {
                    "A": "Detiene el uso del equipo, coloca aviso de 'Fuera de Servicio', anota la falla en el check-list y reporta a supervisor y taller.",
                    "B": "Apaga la máquina de inmediato y avisa al Jefe de Almacén para que no la asignen hasta que Mantenimiento revise el freno.",
                    "C": "Verifica si es solo falta de líquido en el depósito y, de notarlo bajo, avisa a mantenimiento antes de mover cargas.",
                    "D": "Estaciona el montacargas en zona segura, bloquea el encendido si es posible y notifica la falla hidráulica de inmediato."
                }
            },
            2: {
                "enunciado": "Al descargar una paleta de 1.200 kg, la carga mide 1,80 metros de alto y obstruye por completo su visión hacia adelante:",
                "opciones": {
                    "A": "Avanza en reversa a velocidad moderada con visión despejada hacia atrás y toca bocina en cruces y esquinas.",
                    "B": "Conduce en reversa despacio mirando hacia atrás y pide a un compañero que le haga señas en los pasillos angostos.",
                    "C": "Avanza en reversa manteniendo la carga baja y estable y detiene la marcha cada vez que cruza un pasillo peatonal.",
                    "D": "Si el trayecto es muy corto, acomoda la carga un poco más abajo si es posible y avanza en reversa con precaución."
                }
            },
            3: {
                "enunciado": "Al bajar una paleta de mayonesa del rack nota que varias cajas del segundo nivel están aplastadas y con líquido derramado:",
                "opciones": {
                    "A": "Traslada la paleta con cuidado a cuarentena/averías, identifica el daño, asienta no conformidad y avisa al supervisor.",
                    "B": "Baja la paleta completa al piso, separa las cajas dañadas para averías y deja las sanas listas para revisión de calidad.",
                    "C": "Detiene el traslado hacia despacho, lleva la paleta al área de averías y notifica al Jefe de Almacén para registro.",
                    "D": "Aísla la paleta en zona segura para que no gotee en los pasillos y reporta la novedad al supervisor de turno."
                }
            },
            4: {
                "enunciado": "Respecto a su desempeño y autocontrol operando montacargas bajo ritmos acelerados de carga y descarga:",
                "opciones": {
                    "A": "Cuando me apuran mucho en el andén, mantengo la velocidad segura y pido que no me presionen en maniobras estrechas.",
                    "B": "He sentido tensión ante ritmos acelerados, pero mantengo serenidad, velocidad segura y apego estricto a normas.",
                    "C": "Jamás en toda mi vida laboral he sentido presión, cansancio visual ni estrés operando maquinaria pesada.",
                    "D": "Prefiero trabajar con ritmo constante y ordenado antes que apurarme y arriesgar un golpe contra estanterías."
                }
            },
            5: {
                "enunciado": "Al ir a colocar una paleta pesada en el tercer nivel de un rack industrial, nota una abolladura pronunciada en la base:",
                "opciones": {
                    "A": "No coloca carga en ese módulo, señaliza la zona de peligro y reporta la deformación estructural para reparación urgente.",
                    "B": "Ubica la paleta en otro módulo sano cercano y reporta la columna abollada al supervisor para su evaluación.",
                    "C": "Evita cargar ese nivel por precaución y notifica la abolladura al Jefe de Almacén para que lo revise con mantenimiento.",
                    "D": "Coloca la carga solo en un nivel inferior más liviano si el módulo no está comprometido y reporta la falla de inmediato."
                }
            },
            6: {
                "enunciado": "Al abastecer de combustible (GLP o diésel) el montacargas al inicio de la jornada:",
                "opciones": {
                    "A": "Apaga el motor, verifica ausencia de fuentes de ignición, usa guantes, revisa fugas y registra en el control diario.",
                    "B": "Apaga el equipo en zona ventilada, usa guantes de protección y verifica que las conexiones queden firmes antes de encender.",
                    "C": "Realiza el cambio de bombona o surtido con motor apagado y anota el registro al finalizar la ronda de carga.",
                    "D": "Verifica que no haya llamas ni chispas cerca, coloca el combustible con cuidado y registra el consumo en la planilla."
                }
            },
            7: {
                "enunciado": "Al circular con el montacargas sin carga por los pasillos principales del almacén:",
                "opciones": {
                    "A": "Conduce con uñas abajo (15-20 cm del suelo), mástil ligeramente inclinado atrás, respetando velocidad y pasos peatonales.",
                    "B": "Mantiene las uñas bajas cerca del suelo y modera la velocidad al acercarse a las zonas donde hay operarios caminando.",
                    "C": "Circula con las uñas bajas y encendidas las luces o baliza de advertencia para ser visible en los cruces.",
                    "D": "Mantiene las uñas bajas para no golpear estantes y reduce la marcha en cada intersección del almacén."
                }
            },
            8: {
                "enunciado": "Son las 4:50 p.m. (sale a las 5:00 p.m.) y llega una gandola con materia prima urgente que requiere descarga para evitar sobreestadía:",
                "opciones": {
                    "A": "Asume la extensión horaria con compromiso, descarga con máxima seguridad y concentración, y ubica la carga en su sitio.",
                    "B": "Inicia la descarga de las primeras paletas antes de las 5:00 p.m. y coordina con el supervisor si debe completar el resto.",
                    "C": "Descarga con cuidado y orden extendiendo el tiempo necesario para dejar la materia prima resguardada y segura.",
                    "D": "Apoya en la descarga urgente asegurando primero que las áreas de recepción estén libres para maniobrar sin riesgos."
                }
            },
            9: {
                "enunciado": "Sobre la precisión de maniobras y respeto a los peatones que circulan por el almacén:",
                "opciones": {
                    "A": "Jamás en ninguno de mis empleos anteriores he tenido el más mínimo roce con un rack, paleta ni objeto.",
                    "B": "Mantengo distancia de peatones, reduzco velocidad en cruces y uso la bocina de forma preventiva para anunciar el paso.",
                    "C": "Detengo la maniobra si un peatón cruza cerca del radio de giro y espero a que despeje la zona antes de avanzar.",
                    "D": "Respeto los pasillos demarcados, toco bocina en puntos ciegos y mantengo atención constante en los retrovisores."
                }
            },
            10: {
                "enunciado": "Un compañero le pide usar las uñas del montacargas para subirlo al techo a cambiar un bombillo:",
                "opciones": {
                    "A": "Rechaza categóricamente la solicitud recordando que está prohibido elevar personas sin canastilla certificada y arnés.",
                    "B": "Le indica que el montacargas no está habilitado para elevar personas y le sugiere solicitar una escalera segura o andamio.",
                    "C": "Le niega la maniobra por seguridad y le pide consultar al Jefe de Almacén cuál es el equipo autorizado para esa tarea.",
                    "D": "Se niega rotundamente explicando el riesgo grave de caída y notifica al supervisor para que provea el medio adecuado."
                }
            },
            11: {
                "enunciado": "Al mover una paleta hacia despacho nota manchas de aceite y tiras de plástico elástico en el piso del andén:",
                "opciones": {
                    "A": "Detiene la marcha, delimita la zona resbaladiza, apoya en limpiar el aceite con absorbente y retira los plásticos.",
                    "B": "Retira primero los plásticos que puedan enredarse en las ruedas y pide apoyo para aplicar absorbente en el aceite.",
                    "C": "Evita pasar sobre el aceite y notifica de inmediato a limpieza o almacén para que absorban el derrame antes de seguir.",
                    "D": "Baja la carga en un punto seguro cercano y apoya despejando plásticos y aceite para evitar accidentes o averías."
                }
            },
            12: {
                "enunciado": "Al intentar levantar una paleta pesada, las ruedas traseras del montacargas se despegan del suelo por sobrecarga:",
                "opciones": {
                    "A": "Baja la carga de inmediato al suelo, suspende la maniobra, verifica placa de capacidad y divide en dos paletas.",
                    "B": "Baja la paleta suavemente al piso y revisa el peso total de la carga antes de intentar levantarla nuevamente.",
                    "C": "Deposita la carga en el suelo, solicita rearmar la paleta con menor peso y verifica que no supere el límite nominal.",
                    "D": "Baja la carga al piso sin inclinar bruscamente y consulta con el supervisor para fraccionar el peso en dos viajes seguros."
                }
            },
            13: {
                "enunciado": "Durante un traslado, el montacargas sufre recalentamiento súbito en transmisión y empieza a salir humo del motor:",
                "opciones": {
                    "A": "Se detiene en lugar seguro y ventilado, baja horquillas al piso, apaga el motor, señaliza y reporta a Mantenimiento.",
                    "B": "Baja la carga al suelo de inmediato, apaga el motor y avisa al supervisor para que revise la falla antes de moverlo.",
                    "C": "Detiene la máquina lejos de materiales inflamables, baja las uñas, apaga el motor y notifica a Mantenimiento y Seguridad.",
                    "D": "Estaciona en zona despejada, apaga el encendido y mantiene un extintor a mano mientras reporta el recalentamiento."
                }
            },
            14: {
                "enunciado": "En su relación con supervisores frente a observaciones técnicas sobre inclinación o altura de carga:",
                "opciones": {
                    "A": "He recibido observaciones sobre inclinación de carga, aceptando la corrección técnica y ajustando mi maniobra.",
                    "B": "Cuando un supervisor sugiere corregir el ángulo o altura de traslado, aplico el ajuste de inmediato por seguridad.",
                    "C": "Prefiero que me indiquen la prioridad de carga y me dejen ejecutar la maniobra según las reglas de seguridad.",
                    "D": "En todas las empresas donde laboré tuve supervisores de operaciones absolutamente perfectos sin sugerencias."
                }
            },
            15: {
                "enunciado": "Al introducir las uñas en una paleta de doble entrada para descargarla de una gandola:",
                "opciones": {
                    "A": "Ajusta apertura de uñas, nivela horquillas en paralelo al suelo, entra hasta el fondo del palé y levanta suavemente.",
                    "B": "Alinea las horquillas con el centro de la paleta, entra hasta el fondo sin golpear la carga y eleva de forma pareja.",
                    "C": "Verifica que las uñas estén bien separadas para dar estabilidad, entra a fondo y levanta despacio evitando sacudidas.",
                    "D": "Nivela las uñas a la altura de la entrada de la paleta, introduce a fondo y comprueba que la carga esté firme al levantar."
                }
            },
            16: {
                "enunciado": "Un chofer foráneo le ofrece $15 en efectivo para descargarlo primero, saltándose el orden de llegada en almacén:",
                "opciones": {
                    "A": "Rechaza la oferta tajantemente, respeta el orden de llegada fijado por Logística y reporta el intento a Gerencia.",
                    "B": "Le indica que no puede alterar el turno de descarga y que debe esperar el orden asignado por el almacén.",
                    "C": "Rechaza el dinero con firmeza y le aclara que el orden de atención lo define la supervisión y no es negociable.",
                    "D": "Le dice que no acepta propinas ni cambios de turno y avisa al supervisor de almacén sobre el ofrecimiento."
                }
            },
            17: {
                "enunciado": "Al transportar carga por una rampa o plano inclinado dentro de las instalaciones del almacén:",
                "opciones": {
                    "A": "Sube y baja con la carga orientada hacia la parte alta de la rampa (adelante al subir, reversa al bajar) con carga estable.",
                    "B": "Mantiene la carga hacia arriba en la pendiente y baja despacio en reversa controlando el freno en todo momento.",
                    "C": "Evita girar en la rampa, mantiene la carga baja e inclinada hacia atrás y sube o baja en línea recta con control.",
                    "D": "Sube hacia adelante manteniendo la carga estable y baja en reversa despacio para evitar que la carga se vaya hacia adelante."
                }
            },
            18: {
                "enunciado": "En el control diario de combustible nota un consumo notablemente mayor al habitual para las horas del horómetro:",
                "opciones": {
                    "A": "Revisa si hay fugas visibles, asienta las lecturas reales del horómetro y reporta la anomalía a Mantenimiento.",
                    "B": "Anota las horas reales del horómetro y los litros surtidos y avisa a Mantenimiento para que revisen el consumo.",
                    "C": "Verifica el tapón y mangueras visibles por si hay fuga o goteo y reporta el consumo elevado al supervisor.",
                    "D": "Registra los datos exactos del día y notifica la variación de consumo para que lo evalúen en el control de flota."
                }
            },
            19: {
                "enunciado": "Sobre la honradez y el cuidado de la mercancía cuando se cae o daña un bulto durante una maniobra:",
                "opciones": {
                    "A": "Si un bulto se daña en una maniobra, lo aparto de inmediato y lo reporto para que quede registrado en averías.",
                    "B": "Jamás en toda mi vida laboral he sentido la mínima tentación de tomar un producto ajeno ni ocultar un daño.",
                    "C": "Custodio la mercancía con total integridad, reportando cualquier merma o daño accidental por los canales regulares.",
                    "D": "Llevo el producto dañado a la zona de control de calidad o averías y aviso al supervisor para su evaluación."
                }
            },
            20: {
                "enunciado": "Debe apilar paletas de sacos de harina en bloque en el piso del almacén:",
                "opciones": {
                    "A": "Verifica que la paleta base esté sólida y nivelada, alinea verticalmente respetando altura máxima y mantiene frentes ordenados.",
                    "B": "Coloca cada paleta bien centrada sobre la inferior, cuidando que no queden sobresalientes ni inclinadas hacia los lados.",
                    "C": "Revisa que el piso y la base estén firmes, respeta la altura límite de apilamiento y deja espacio seguro entre bloques.",
                    "D": "Alinea las pilas de forma recta y uniforme y verifica que los sacos no estén rasgados antes de levantar el siguiente nivel."
                }
            },
            21: {
                "enunciado": "Al culminar el turno y dejar el montacargas listo para su resguardo nocturno:",
                "opciones": {
                    "A": "Estaciona en área designada, baja horquillas al suelo, inclina mástil adelante, aplica freno, apaga motor, retira llave y reporta.",
                    "B": "Lo deja estacionado en el área asignada con las uñas abajo en el suelo, freno puesto, motor apagado y llave retirada.",
                    "C": "Completa el estacionamiento seguro, baja las horquillas, apaga el equipo y entrega la llave y el reporte del turno.",
                    "D": "Verifica que quede en zona plana, uñas apoyadas en el suelo, freno de mano aplicado, apagado y sin llave pegada."
                }
            },
            22: {
                "enunciado": "Empieza a llover fuerte en el patio externo y debe mover paletas de cartón corrugado hacia el almacén techado:",
                "opciones": {
                    "A": "Baja la velocidad a paso peatonal, aumenta distancia de seguridad, protege con plástico y conduce con precaución en piso mojado.",
                    "B": "Cubre las paletas con plástico antes de sacarlas y conduce despacio evitando frenazos bruscos en el patio mojado.",
                    "C": "Traslada las paletas lo más rápido posible sin perder el control, protegiéndolas del agua y cuidando los giros en piso húmedo.",
                    "D": "Espera unos minutos si la lluvia es torrencial para proteger el cartón y traslada con precaución apenas baje la intensidad."
                }
            },
            23: {
                "enunciado": "En la inspección diaria nota que una cadena de elevación del mástil está destensada o con un eslabón fisurado:",
                "opciones": {
                    "A": "Informa de inmediato a Mantenimiento, no opera elevación con carga y espera ajuste o reemplazo antes de mover peso.",
                    "B": "Detiene el uso de la máquina para cargas y avisa al supervisor para que Mantenimiento revise la cadena antes de operar.",
                    "C": "Coloca aviso de precaución en el equipo y reporta la fisura de la cadena para su reparación inmediata.",
                    "D": "No eleva cargas pesadas con ese equipo y notifica la novedad al Jefe de Almacén y Mantenimiento."
                }
            },
            24: {
                "enunciado": "Sobre su autocontrol ante reclamos de transportistas impacientes o llamados de atención en el patio:",
                "opciones": {
                    "A": "Mantengo la calma y les explico con educación que estoy trabajando de forma segura para evitar accidentes con su carga.",
                    "B": "He sentido tensión con choferes impacientes, pero mantengo compostura, educación y maniobro con rigor y seguridad.",
                    "C": "Poseo una serenidad inalterable; absolutamente ningún conflicto, calor extremo ni reclamo me ha molestado jamás.",
                    "D": "Ignoro las presiones verbales y me concentro en ejecutar la maniobra correctamente y en orden."
                }
            },
            25: {
                "enunciado": "Un supervisor de turno pide sobrecargar el montacargas con 500 kg por encima del límite nominal para vaciar una gandola rápido:",
                "opciones": {
                    "A": "Explica con respeto técnico el riesgo de accidente y daño al equipo, y divide la carga respetando la capacidad nominal.",
                    "B": "Le indica que el equipo no soporta ese sobrepeso de forma segura y le propone mover la carga en dos viajes rápidos.",
                    "C": "Se niega a sobrecargar la máquina por seguridad y verifica el peso de cada paleta para operar dentro del límite.",
                    "D": "Advierte el riesgo de pérdida de estabilidad o falla hidráulica y fracciona la carga para trabajar con seguridad."
                }
            },
            26: {
                "enunciado": "Durante el movimiento en almacén nota una caja caída en el pasillo bloqueando el tránsito de otros equipos:",
                "opciones": {
                    "A": "Detiene el montacargas con freno, recoge la caja, revisa su estado, la coloca en su estiba y despeja el pasillo.",
                    "B": "Baja del equipo en lugar seguro, aparta la caja hacia un lado fuera de la línea de tránsito y avisa para reubicarla.",
                    "C": "Detiene la marcha, recoge la caja y la lleva a su estiba correspondiente para mantener la vía libre de obstáculos.",
                    "D": "Se detiene, verifica que la caja no esté rota y la acomoda en su sitio antes de continuar circulando por el pasillo."
                }
            },
            27: {
                "enunciado": "Debe extender la jornada 45 minutos para apoyar en el despeje y orden de despacho antes de una auditoría operativa:",
                "opciones": {
                    "A": "Asume la labor con compromiso y colaboración, apoya el despeje del andén y deja los equipos en orden y resguardo.",
                    "B": "Apoya el tiempo adicional requerido acomodando las paletas del área de despacho y dejando el pasillo libre.",
                    "C": "Coordina con el supervisor las tareas de orden más urgentes para cumplir el apoyo y dejar el área lista.",
                    "D": "Realiza el traslado y orden de las cargas indicadas y guarda el montacargas al concluir el apoyo."
                }
            },
            28: {
                "enunciado": "Al acomodar cargas en despacho nota que un palé tiene una tabla rota en la base y la mercancía queda inclinada:",
                "opciones": {
                    "A": "Baja la carga con cuidado, solicita traspaso a un palé sano, asegura la mercancía y la ubica sin riesgo de caída.",
                    "B": "Baja la paleta a zona segura y pide apoyo para pasar la mercancía a otra paleta en buen estado antes de despachar.",
                    "C": "No la monta al camión en ese estado y avisa para reestibar sobre una base sana y evitar daños en el transporte.",
                    "D": "Traslada la carga con precaución a un área de reempaque o reestiba y reporta la paleta dañada."
                }
            },
            29: {
                "enunciado": "En su relación con otros operadores cuando felicitan a alguien por su destreza o cuidado de la máquina:",
                "opciones": {
                    "A": "Jamás en toda mi vida profesional he sentido la mínima envidia, recelo ni molestia cuando felicitan a otro operador.",
                    "B": "A veces siento sana emulación o deseo de destacar, enfocándome en cuidar la máquina, evitar averías y ser exacto.",
                    "C": "Considero que a veces se nota más la velocidad de carga que el cuidado preventivo de la maquinaria.",
                    "D": "Me concentro estrictamente en operar con seguridad y cuidado sin comparar mi reconocimiento con el de otros."
                }
            },
            30: {
                "enunciado": "Dirección le pide realizar una inspección reservada del estado mecánico y consumo real de montacargas de otros turnos:",
                "opciones": {
                    "A": "Ejecuta inspección con sigilo: audita horómetros, combustible, uñas y cadenas, y entrega informe reservado a Dirección.",
                    "B": "Revisa los equipos en los horarios indicados, anota lecturas de horómetro y estado físico y reporta solo a Dirección.",
                    "C": "Verifica el estado de frenos, cadenas, fugas y consumo de cada unidad y presenta el reporte privado a Dirección.",
                    "D": "Realiza la revisión técnica de las unidades asignadas y entrega el detalle de novedades directamente a Dirección."
                }
            }
        }
    },

    # =========================================================================
    # 25. SUPERVISOR DE COBRANZA Y RECUPERACIÓN DE CARTERA (CJS-SCB) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "25_SUPERVISOR_DE_COBRANZA": {
        "codigo": "CJS-SCB",
        "titulo": "EVALUACIÓN PSICOTÉCNICA EN SUPERVISIÓN DE COBRANZA Y RECUPERACIÓN DE CARTERA",
        "instrucciones": "Lea con atención cada situación laboral, de recuperación de cartera y análisis crediticio. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de actuar; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "Un asesor insiste en liberar un pedido bloqueado por facturas vencidas a más de 45 días, asegurando que el cliente pagará mañana:",
                "opciones": {
                    "A": "Autoriza liberar solo un pedido pequeño de contado o con un abono parcial mínimo para mantener el movimiento comercial.",
                    "B": "Consulta el caso con el analista de cobranzas y la gerencia administrativa antes de tomar una decisión de excepción.",
                    "C": "Le pide al asesor traer el compromiso firmado por el cliente o un soporte de transferencia en proceso para evaluar.",
                    "D": "Mantiene el bloqueo en sistema, evalúa solvencia real, exige abono sustancial confirmado y supedita liberación a política."
                }
            },
            2: {
                "enunciado": "A primera hora (8:00 a.m.) debe solicitar estados de cuenta a Gerencia Administrativa para conciliar los cobros de ayer:",
                "opciones": {
                    "A": "Solicita formalmente los estados de cuenta a primera hora, cruza transferencias y depósitos con facturas y aplica fondos.",
                    "B": "Avanza conciliando los cobros que ya tienen comprobante bancario claro y solicita los estados faltantes a media mañana.",
                    "C": "Revisa primero los reportes de cobranza de los asesores para tener listos los montos a cotejar cuando lleguen los estados.",
                    "D": "Consulta con Administración si el banco ya actualizó los movimientos de cierre antes de iniciar el cruce diario."
                }
            },
            3: {
                "enunciado": "Al auditar la Ruta P60 (Créditos a Empleados) detecta dos colaboradores con saldos vencidos sin descuento aplicado en nómina:",
                "opciones": {
                    "A": "Notifica de inmediato a Talento Humano y Administración con el reporte P60 solicitando aplicar el descuento acordado.",
                    "B": "Conversa primero en privado con ambos empleados para confirmar si acordaron algún aplazamiento con Talento Humano.",
                    "C": "Incluye la observación en el informe semanal de cartera para que Nómina aplique los descuentos en el próximo cierre.",
                    "D": "Verifica el estado de cuenta de cada préstamo y envía la relación a Administración para validar por qué no se descontó."
                }
            },
            4: {
                "enunciado": "Respecto a su desempeño y temple ante metas exigentes de recuperación de cartera y liquidez:",
                "opciones": {
                    "A": "En cierres de mes difíciles priorizo las llamadas a clientes con mayor monto vencido para maximizar el retorno rápido.",
                    "B": "He sentido tensión y desgaste mental negociando con morosos, pero mantengo serenidad, firmeza y estrategia.",
                    "C": "Jamás en toda mi vida profesional he sentido preocupación, fatiga ni estrés al gestionar cobranzas difíciles.",
                    "D": "Prefiero apoyar de cerca a los asesores con mayor cartera vencida antes que presionar a todos por igual."
                }
            },
            5: {
                "enunciado": "En la Ruta P50 (Clientes Internos de la Empresa) nota pedidos despachados a una unidad interna sin cargo contable registrado:",
                "opciones": {
                    "A": "Audita la operación, emite el cargo correspondiente en Ruta P50, valida con el responsable interno y concilia inventario.",
                    "B": "Solicita al responsable de esa unidad interna que reconozca el consumo y firme la orden de cargo para regularizar.",
                    "C": "Registra el movimiento como pendiente por conciliar en Ruta P50 y lo revisa junto a Contabilidad al cierre del mes.",
                    "D": "Verifica con Almacén si esas salidas correspondieron a reposición de consumo interno antes de generar el cargo."
                }
            },
            6: {
                "enunciado": "Al recibir al final de la tarde los cheques cobrados en calle por los asesores de ventas:",
                "opciones": {
                    "A": "Llena el formato de control detallando banco, número, monto y cliente, y los entrega a diario bajo firma a Administración.",
                    "B": "Verifica que cada cheque coincida con su factura y recibo, los guarda en caja fuerte y los entrega al día siguiente.",
                    "C": "Revisa firmas, fechas y montos al recibirlos y los entrega a Administración junto con el cierre consolidado de la tarde.",
                    "D": "Anota los cheques en el cuadre diario y coordina con el mensajero o administración su entrega formal."
                }
            },
            7: {
                "enunciado": "Al auditar la cartera general identifica 15 clientes comerciales que superan los 31 días de atraso en sus pagos:",
                "opciones": {
                    "A": "Ejecuta gestión telefónica inmediata, documenta compromisos de pago, envía estados actualizados y coordina con asesores.",
                    "B": "Envía los estados de cuenta vencidos a los asesores de cada zona para que prioricen el cobro en sus visitas de hoy.",
                    "C": "Bloquea preventivamente a los clientes con más de 31 días y programa llamadas escalonadas durante la semana.",
                    "D": "Clasifica los 15 casos por monto y antigüedad para contactar primero a los de mayor exposición financiera."
                }
            },
            8: {
                "enunciado": "Son las 4:50 p.m. (sale a las 5:00 p.m.) y Gerencia pide con urgencia el listado de clientes bloqueados para el corte nocturno:",
                "opciones": {
                    "A": "Asume la extensión horaria, procesa últimas conciliaciones bancarias, actualiza bloqueados y remite a Ventas y Facturación.",
                    "B": "Envía el listado actualizado con los cobros confirmados hasta las 4:45 p.m. y avisa que los últimos entrarán mañana.",
                    "C": "Solicita a la analista de cobranzas enviar el reporte de bloqueos del día apenas termine de cuadrar los últimos abonos.",
                    "D": "Remite el listado de bloqueos y aclara qué clientes están en evaluación de liberación por pagos recibidos hoy."
                }
            },
            9: {
                "enunciado": "Sobre la exactitud en el cálculo de saldos morosos, fechas valor y comprobantes de retención:",
                "opciones": {
                    "A": "Jamás en ninguno de mis empleos anteriores he cometido un error de digitación ni tenido diferencia en cobranzas.",
                    "B": "Cuando un cliente paga el monto de la factura menos una diferencia mínima de redondeo, la concilio para no trancar.",
                    "C": "Reviso meticulosamente cada cifra, fecha valor y retención para que el estado de cuenta refleje el saldo exacto.",
                    "D": "Confío en el cálculo automático del sistema administrativo y reviso manualmente solo las cuentas con reclamos."
                }
            },
            10: {
                "enunciado": "Un comerciante moroso ofrece $100 en efectivo por fuera si le borra del sistema el historial de mora y le abre crédito:",
                "opciones": {
                    "A": "Rechaza el dinero y le explica que no puede alterar el historial crediticio ni abrir crédito sin cumplir políticas.",
                    "B": "Le indica que el historial del sistema no es modificable y le propone un plan de abonos formales para recuperar crédito.",
                    "C": "Declina la oferta y corta la comunicación sin escalar el incidente para evitar roces prolongados con el comerciante.",
                    "D": "Rechaza rotundamente la propuesta, ratifica inalterabilidad del historial y reporta el intento a Administración y Legal."
                }
            },
            11: {
                "enunciado": "Al llamar a un cliente con 35 días de mora, asegura que hace dos semanas pagó en efectivo al vendedor de la ruta:",
                "opciones": {
                    "A": "Pide al cliente copia del recibo firmado por el asesor, coteja de inmediato con caja y alerta a Supervisión de Ventas.",
                    "B": "Anota el reclamo del cliente y consulta primero con el vendedor si recibió ese efectivo antes de llamar al cliente de nuevo.",
                    "C": "Revisa el historial de ingresos de esa ruta de los últimos 15 días para ver si figura algún abono sin aplicar.",
                    "D": "Solicita al cliente enviar foto del recibo por WhatsApp y le indica que mantendrá el seguimiento mientras verifica."
                }
            },
            12: {
                "enunciado": "Un asesor pide liberar un pedido urgente asegurando que el cliente transfirió, pero el dinero aún no figura en cuenta:",
                "opciones": {
                    "A": "Explica la norma de liberar solo con fondos disponibles en cuenta para prevenir fraudes por comprobantes falsos.",
                    "B": "Pide al asesor confirmar con el banco emisor o enviar el comprobante detallado y revisa nuevamente en 30 minutos.",
                    "C": "Consulta con Gerencia Administrativa si autorizan liberar el pedido de un cliente solvente con comprobante en revisión.",
                    "D": "Retiene la liberación hasta que el banco refleje el abono y avisa al asesor apenas se confirme en cuenta."
                }
            },
            13: {
                "enunciado": "Un cliente nuevo pide crédito de $5.000, pero sus estados muestran pérdidas y sus referencias bancarias reflejan cheques devueltos:",
                "opciones": {
                    "A": "Emite dictamen técnico desfavorable para el crédito, propone iniciar de contado o contra entrega y protege el patrimonio.",
                    "B": "Recomienda aprobar un monto menor inicial (por ejemplo $1.000) con seguimiento semanal estricto en lugar de $5.000.",
                    "C": "Sugiere solicitar fiador solidario o garantía adicional antes de emitir una aprobación crediticia a ese cliente.",
                    "D": "Informa a Gerencia los hallazgos negativos y sugiere mantener la cuenta de contado hasta acumular seis meses de compras."
                }
            },
            14: {
                "enunciado": "En su relación con supervisores de ventas frente a límites de crédito y bloqueos en empleos anteriores:",
                "opciones": {
                    "A": "He tenido divergencias técnicas sobre límites de crédito con supervisores, defendiendo políticas con datos y respeto.",
                    "B": "Cuando un supervisor insiste en liberar un cliente con mora leve, busco puntos medios que no comprometan el cobro.",
                    "C": "Prefiero aplicar las políticas de crédito con objetividad y dejar que Gerencia resuelva las excepciones comerciales.",
                    "D": "En todas las empresas donde laboré tuve equipos de ventas absolutamente perfectos sin clientes morosos."
                }
            },
            15: {
                "enunciado": "Al recibir cobros de la fuerza de ventas nota comprobantes de retención de IVA e ISLR con RIF equivocado:",
                "opciones": {
                    "A": "Devuelve los comprobantes, explica la no deducibilidad fiscal y exige corrección con el cliente antes de descargar cartera.",
                    "B": "Recibe el pago del monto neto y da al asesor hasta el cierre de la semana para traer el comprobante corregido.",
                    "C": "Aplica el abono por el monto transferido o en efectivo y deja el comprobante observado para corregirlo con el cliente.",
                    "D": "Consulta con Contabilidad si esos comprobantes con RIF errado pueden corregirse mediante carta aclaratoria del cliente."
                }
            },
            16: {
                "enunciado": "Al emitir el listado matutino de bloqueados, un mayorista clave cayó en bloqueo automático por un saldo de $5 de ajuste:",
                "opciones": {
                    "A": "Analiza el estatus, identifica diferencia menor de redondeo, gestiona ajuste administrativo y autoriza avisando a Ventas.",
                    "B": "Avisa de inmediato al asesor de ventas y a Administración para que revisen ese saldo de $5 y desbloqueen si procede.",
                    "C": "Mantiene el bloqueo preventivo y pide al asesor cobrar los $5 en su próxima visita para dejar la cuenta en cero.",
                    "D": "Consulta con Gerencia Administrativa si procede ajustar ese saldo mínimo para no frenar el pedido del cliente mayorista."
                }
            },
            17: {
                "enunciado": "Debe establecer el cronograma mensual de cobros y plazos para la temporada alta de ventas de la distribuidora:",
                "opciones": {
                    "A": "Diseña cronograma equilibrando plazos según rotación y pago por canal, fija días de gestión y coordina con Ventas.",
                    "B": "Establece recordatorios de vencimiento 5 días antes de cada factura para acelerar la recuperación durante la temporada.",
                    "C": "Mantiene los plazos vigentes por canal y refuerza el seguimiento telefónico en los días de mayor flujo de caja.",
                    "D": "Coordina con Ventas las fechas de corte de cada ruta para alinear las visitas de cobro con los días de pago del cliente."
                }
            },
            18: {
                "enunciado": "Detecta una factura a crédito de hace 60 días sin firma ni sello de recepción del cliente en el archivo físico:",
                "opciones": {
                    "A": "Levanta no conformidad formal, coordina con Despacho y Ventas recolección urgente del soporte y asegura base legal.",
                    "B": "Pide a Cobranzas verificar si el cliente ya abonó o reconoció la deuda antes de solicitar la firma física en calle.",
                    "C": "Solicita a Logística ubicar la guía de despacho o copia del chofer para verificar si allí consta la recepción del pedido.",
                    "D": "Reporta la falta de firma en el control de cartera y pide al asesor obtener el sello en su próxima visita."
                }
            },
            19: {
                "enunciado": "Sobre la confidencialidad de saldos deudores, límites de crédito y solvencia de los clientes:",
                "opciones": {
                    "A": "Comparto el estatus crediticio de un cliente con su asesor de ventas para que gestione su cartera con información clara.",
                    "B": "Jamás en toda mi vida profesional he sentido la mínima curiosidad por mirar un estado financiero ajeno.",
                    "C": "Custodio información financiera de clientes, saldos y solvencia bajo estricta reserva y secreto profesional.",
                    "D": "Mantengo los reportes de morosidad restringidos a la carpeta del departamento para evitar filtraciones innecesarias."
                }
            },
            20: {
                "enunciado": "En un canal institucional los pagos se cargan con 5 días de retraso en sistema por falta de personal, frenando pedidos:",
                "opciones": {
                    "A": "Reestructura el flujo diario, prioriza conciliación bancaria matutina y garantiza actualización oportuna para liberar pedidos.",
                    "B": "Solicita a Gerencia Administrativa apoyo temporal de un analista para poner al día el registro de ese canal.",
                    "C": "Prioriza registrar primero los pagos de los clientes institucionales que tienen pedidos urgentes pendientes por despachar.",
                    "D": "Establece un horario fijo diario para conciliar ese canal y comunica a Ventas las horas exactas de actualización."
                }
            },
            21: {
                "enunciado": "Debe presentar el informe periódico de cobranza a Dirección (rotación de cartera, días calle, efectividad y bloqueados):",
                "opciones": {
                    "A": "Consolida días calle (DSO), monto recuperado vs. meta, detalle de mora mayor a 31 días y estado de rutas P50 y P60.",
                    "B": "Presenta el porcentaje de recuperación mensual, el monto total vencido y el listado de clientes con mayor morosidad.",
                    "C": "Entrega las métricas de efectividad de cobro por ruta y por asesor junto con el resumen de clientes bloqueados.",
                    "D": "Destaca la cobranza recuperada frente a la meta y detalla las cuentas vencidas con mayor impacto en liquidez."
                }
            },
            22: {
                "enunciado": "Un cliente con deuda vencida de $3.000 pide un acuerdo de pago en 4 cuotas semanales por falta temporal de liquidez:",
                "opciones": {
                    "A": "Analiza la propuesta, exige inicial en el acto, formaliza convenio firmado con garantías, suspende créditos y controla semanalmente.",
                    "B": "Le solicita un abono inicial inmediato del 30% y evalúa con Gerencia Administrativa aceptar el saldo en cuotas cortas.",
                    "C": "Le plantea un acuerdo de pago en 3 cuotas quincenales con compromiso firmado y bloquea nuevos créditos hasta cancelar.",
                    "D": "Verifica su historial previo de cumplimiento y, si es bueno, estructura un cronograma de pagos con seguimiento estricto."
                }
            },
            23: {
                "enunciado": "En Ruta P50 (Clientes Internos) una sucursal de la empresa acumula saldos pendientes de inventario hace más de 60 días:",
                "opciones": {
                    "A": "Convoca reunión con el encargado de la sucursal y Administración, audita consumos y transferencias, y regulariza cargos.",
                    "B": "Envía el estado de cuenta interno al encargado de la sucursal solicitando liquidar o justificar las transferencias vencidas.",
                    "C": "Revisa los soportes de envío de inventario hacia esa sucursal para identificar qué facturas internas están sin cruzar.",
                    "D": "Reporta el atraso de la sucursal a Gerencia Administrativa para que definan cómo regularizar el saldo interno."
                }
            },
            24: {
                "enunciado": "Sobre su autocontrol emocional y asertividad al negociar con clientes morosos hostiles o alterados:",
                "opciones": {
                    "A": "Mantengo un tono firme y claro recordando las condiciones crediticias aceptadas para encauzar el cobro sin perder el control.",
                    "B": "He enfrentado clientes agresivos o alterados, pero mantengo compostura, educación y busco soluciones de pago viables.",
                    "C": "Poseo una serenidad inalterable; absolutamente ninguna ofensa, discusión ni reclamo me ha incomodado jamás.",
                    "D": "Si la llamada se torna muy tensa, propongo retomarla en unas horas o coordinar una reunión presencial con el supervisor."
                }
            },
            25: {
                "enunciado": "Un asesor pide recibir un cheque sin fondos confirmados para liberar un pedido, asegurando que el lunes entra el dinero:",
                "opciones": {
                    "A": "Rechaza recibir instrumentos sin fondos, ratifica prevención de riesgo financiero y mantiene el pedido retenido hasta liquidar.",
                    "B": "Le indica que no puede liberar el pedido con cheque sin fondos y le pide gestionar transferencia o efectivo confirmado.",
                    "C": "Le explica que recibir un cheque sin fondos expone a la empresa a comisiones y devoluciones, manteniendo la restricción.",
                    "D": "Consulta con Gerencia Administrativa si existe alguna excepción para ese cliente antes de rechazar el cheque."
                }
            },
            26: {
                "enunciado": "Al revisar cheques recibidos de asesores nota que uno no está a nombre de la empresa y no lleva cruzamiento:",
                "opciones": {
                    "A": "Devuelve el cheque al asesor, explica la norma de emisión a nombre de la empresa y cruzado, y exige instrumento conforme.",
                    "B": "No lo recibe para depósito y pide al asesor que el cliente emita un cheque nuevo correctamente endosado o a nombre de la empresa.",
                    "C": "Consulta con Administración si el banco admite ese cheque con endoso del beneficiario original antes de rechazarlo.",
                    "D": "Le indica al asesor que por políticas de control interno solo se aceptan cheques emitidos a razón social de la empresa."
                }
            },
            27: {
                "enunciado": "Presidencia solicita extender la jornada para auditar a fondo la cartera ante un cierre fiscal extraordinario:",
                "opciones": {
                    "A": "Asume la extensión con rigor técnico, audita saldos mayores a 31 días, concilia abonos y entrega informe saneado.",
                    "B": "Avanza la auditoría de las cuentas de mayor monto y antigüedad y deja los ajustes menores listos para cerrar mañana.",
                    "C": "Coordina con su equipo de cobranzas revisar los saldos vencidos y consolidar las conciliaciones pendientes esta tarde.",
                    "D": "Entrega el corte actualizado de cartera vencida y abonos conciliados y detalla las partidas en revisión."
                }
            },
            28: {
                "enunciado": "Respecto al archivo y resguardo de expedientes crediticios de clientes comerciales:",
                "opciones": {
                    "A": "Mantiene expedientes ordenados con RIF vigente, estados financieros, referencias confirmadas y garantías bajo llave.",
                    "B": "Archiva las carpetas de crédito por orden alfabético con sus recaudos básicos y actualiza al renovar líneas de crédito.",
                    "C": "Conserva los expedientes completos en archivo y lleva un control digital de las fechas de vencimiento de recaudos.",
                    "D": "Revisa periódicamente que los clientes con crédito activo tengan su documentación fiscal y de solvencia al día."
                }
            },
            29: {
                "enunciado": "En su relación con otros supervisores administrativos cuando felicitan a alguien por su gestión:",
                "opciones": {
                    "A": "Jamás en toda mi vida profesional he sentido el menor recelo, envidia o molestia cuando felicitan a otro supervisor.",
                    "B": "A veces siento sana emulación o deseo de mayor reconocimiento, enfocándome en mantener cartera sana y liquidez.",
                    "C": "Considero que el trabajo de cobranzas suele notarse más cuando hay mora que cuando la recuperación fluye bien.",
                    "D": "Me concentro estrictamente en los resultados de mi cartera sin comparar mi reconocimiento con el de otros."
                }
            },
            30: {
                "enunciado": "Presidencia le pide auditar en reserva presuntas cobranzas en efectivo no declaradas en una ruta de ventas:",
                "opciones": {
                    "A": "Ejecuta auditoría con sigilo: visita clientes, coteja facturas vs. recibos y depósitos, y reporta reservadamente a Presidencia.",
                    "B": "Cruza primero en oficina los recibos emitidos y facturas cobradas de esa ruta antes de realizar verificaciones en calle.",
                    "C": "Solicita a Presidencia realizar la verificación de campo de forma discreta y entregar el informe directo sin intermediarios.",
                    "D": "Pide apoyo a un auditor interno para contrastar los saldos de los clientes de esa ruta y validar cualquier diferencia."
                }
            }
        }
    },

    # =========================================================================
    # 26. SUPERVISOR DE LOGÍSTICA, ALMACÉN Y DESPACHO (CJS-GLA) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "26_SUPERVISOR_DE_LOGISTICA": {
        "codigo": "CJS-GLA",
        "titulo": "EVALUACIÓN PSICOTÉCNICA EN GESTIÓN DE LOGÍSTICA, ALMACÉN Y DESPACHO",
        "instrucciones": "Lea con atención cada situación de supervisión, almacén y despacho. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de actuar; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "Al revisar carpetas de flota para ruta foránea detecta que dos camiones tienen RCV y permiso sanitario vencidos:",
                "opciones": {
                    "A": "Frena de inmediato la salida de ambas unidades, reasigna carga a vehículos al día y tramita renovación urgente.",
                    "B": "Retiene las dos unidades y notifica a Gerencia Administrativa y Transporte para reasignar la carga a otras unidades.",
                    "C": "Permite despachar únicamente la unidad que tiene el RCV vigente y retiene la que tiene ambos documentos vencidos.",
                    "D": "Verifica si el trámite de renovación ya fue pagado y está en proceso antes de decidir si reasigna las rutas."
                }
            },
            2: {
                "enunciado": "En recepción de proveedor foráneo nota 50 bultos de alimento con fecha de vencimiento menor a 30 días:",
                "opciones": {
                    "A": "No acepta el lote de fecha corta según política de recepción, levanta no conformidad y notifica a Compras y Administración.",
                    "B": "Separa los 50 bultos en zona de cuarentena y consulta con Compras y Gerencia si aceptan el lote con acuerdo especial.",
                    "C": "Rechaza el ingreso de esos 50 bultos en la guía de recepción y deja pasar el resto del cargamento en buen estado.",
                    "D": "Verifica si el producto tiene rotación rápida en clientes mayoristas y consulta a Ventas antes de rechazar el lote."
                }
            },
            3: {
                "enunciado": "Al inspeccionar la carga de un camión de 8 toneladas observa el 70% del peso en la parte trasera, desbalanceando ejes:",
                "opciones": {
                    "A": "Detiene la carga, corrige la estiba balanceando el peso sobre los ejes, asegura carga trabada y verifica seguridad vial.",
                    "B": "Ordena reacomodar los bultos más pesados hacia el centro y el frente del furgón para equilibrar la carga antes de salir.",
                    "C": "Pide al despachador y ayudantes redistribuir el peso en el furgón y revisa nuevamente el camión antes de dar salida.",
                    "D": "Revisa el peso por eje y hace retirar o mover los pedidos pesados del fondo para evitar sobrecarga trasera."
                }
            },
            4: {
                "enunciado": "Respecto a su liderazgo y autocontrol ante picos fuertes de despacho, fallas mecánicas y presión operativa:",
                "opciones": {
                    "A": "Ante picos altos de despacho priorizo organizar las salidas por urgencia de ruta para evitar que la flota se tranque.",
                    "B": "He sentido alta exigencia física y mental ante picos y fallas, pero mantengo autocontrol, orden y serenidad.",
                    "C": "Jamás en toda mi vida profesional he sentido estrés, preocupación ni cansancio liderando almacén o transporte.",
                    "D": "Prefiero supervisar directamente en el andén los momentos críticos y delegar las rutinas diarias en mis encargados."
                }
            },
            5: {
                "enunciado": "En revisión de inventarios detecta lotes de alta rotación próximos a vencer que quedaron detrás de mercancía nueva:",
                "opciones": {
                    "A": "Aplica FIFO/PEPS de inmediato, reubica el lote al frente y coordina con Ventas y Administración su salida prioritaria.",
                    "B": "Reubica físicamente los lotes próximos a vencer al frente de la estiba y notifica a Ventas para que los impulsen.",
                    "C": "Separa los lotes con fecha más corta en un área visible y avisa a Gerencia de Ventas para planificar su rotación.",
                    "D": "Corrige el orden en las estibas para que salgan primero y revisa por qué quedaron detrás de la mercancía nueva."
                }
            },
            6: {
                "enunciado": "Al auditar el control de combustible de flota y planta eléctrica detecta un camión con consumo 35% mayor sin justificación:",
                "opciones": {
                    "A": "Inicia auditoría técnica: revisa motor y posibles fugas, cruza kilómetros vs. litros surtidos y eleva informe a Gerencia.",
                    "B": "Solicita a Mantenimiento revisar el camión por posibles fugas o fallas y coteja los registros de surtido de la semana.",
                    "C": "Revisa el kilometraje recorrido y las cargas de combustible de ese camión en los últimos días para detectar desvíos.",
                    "D": "Conversa con el chofer para verificar si hubo rutas distintas o tráfico pesado y revisa el rendimiento mecánico."
                }
            },
            7: {
                "enunciado": "Ocurre un accidente en el andén donde un ayudante sufre una torcedura fuerte de tobillo al bajar de un camión:",
                "opciones": {
                    "A": "Brinda primeros auxilios inmediatos, gestiona traslado a centro asistencial y reporta formalmente a Gerencia y Seguridad.",
                    "B": "Asiste al trabajador, coordina su traslado inmediato a la clínica o centro de salud y notifica a Talento Humano y Gerencia.",
                    "C": "Verifica el estado del tobillo, facilita el traslado a atención médica de inmediato y registra el accidente en el reporte.",
                    "D": "Inmoviliza con cuidado, gestiona el traslado urgente a asistencia médica y avisa a la familia y a la Gerencia."
                }
            },
            8: {
                "enunciado": "Son las 4:55 p.m. (sale a las 5:00 p.m.) y una cuadrilla debe hacer jornada nocturna por llegada tardía de una gandola primaria:",
                "opciones": {
                    "A": "Asume la extensión horaria, coordina cena y transporte seguro del personal al finalizar y supervisa hasta dejar resguardado.",
                    "B": "Organiza el turno de descarga nocturna, garantiza alimentación y retorno seguro del equipo y supervisa el inicio.",
                    "C": "Coordina con los operarios disponibles el apoyo nocturno, gestiona el transporte de salida y deja consignas claras.",
                    "D": "Acompaña la descarga inicial, asegura logística de cena y transporte para el equipo y verifica el cierre del resguardo."
                }
            },
            9: {
                "enunciado": "Sobre el control de inventarios de repuestos, baterías, neumáticos y herramientas de transporte:",
                "opciones": {
                    "A": "Jamás en ninguno de mis empleos anteriores se me ha extraviado una herramienta ni tenido diferencia de inventario.",
                    "B": "Llevo control de entradas y salidas de repuestos y baterías y reviso periódicamente las existencias del taller.",
                    "C": "Mantengo inventario estricto de repuestos, baterías y herramientas, auditando vida útil y exigiendo orden de taller.",
                    "D": "Verifico que cada repuesto o batería entregada quede registrada con fecha, unidad y responsable en el control."
                }
            },
            10: {
                "enunciado": "Un chofer avisa por teléfono que tuvo un choque en carretera foránea, sin heridos pero con golpe en la carrocería:",
                "opciones": {
                    "A": "Brinda asistencia al chofer, notifica al seguro de la empresa, coordina resguardo de carga y levanta minuta formal.",
                    "B": "Verifica que el chofer esté bien, contacta al seguro y a Seguridad Vial y coordina la atención de la unidad y carga.",
                    "C": "Acompaña al chofer en el reporte a tránsito y al seguro, verifica el estado de la mercancía y notifica a Gerencia.",
                    "D": "Indica al chofer permanecer en el sitio seguro, activa protocolo con aseguradora y coordina el respaldo logístico."
                }
            },
            11: {
                "enunciado": "Supervisores de ventas reclaman que las órdenes de pedido no se despachan en los tiempos acordados:",
                "opciones": {
                    "A": "Audita preparación y estiba, sincroniza ventanas horarias con Despacho y fija cronograma monitoreado en tiempo real.",
                    "B": "Revisa dónde se acumulan demoras entre facturación, armado y carga y ajusta los horarios de salida con Despacho.",
                    "C": "Coordina con Ventas las horas límite de carga de cada ruta para mejorar el cumplimiento de los tiempos de entrega.",
                    "D": "Verifica el flujo de preparación de pedidos en almacén y corrige los cuellos de botella en el montaje de camiones."
                }
            },
            12: {
                "enunciado": "Al revisar la planta eléctrica de emergencia nota bajo nivel de combustible y mantenimiento preventivo vencido hace dos meses:",
                "opciones": {
                    "A": "Gestiona por Administración compra de filtros y aceite para mantenimiento, abastece combustible y asegura operatividad.",
                    "B": "Solicita el suministro de combustible de inmediato y programa el mantenimiento preventivo con el técnico o taller.",
                    "C": "Completa el nivel de combustible de reserva y coordina la revisión preventiva para que el equipo responda ante cortes.",
                    "D": "Reporta a Administración la necesidad de mantenimiento y combustible para dejar la planta operativa sin demoras."
                }
            },
            13: {
                "enunciado": "En verificación matutina detecta que un camión tiene frenos desgastados y fuga de líquido en una rueda delantera:",
                "opciones": {
                    "A": "Retiene la unidad en taller, prohíbe su salida por riesgo grave y gestiona compra urgente de repuestos y reparación.",
                    "B": "Impide que salga a ruta y notifica de inmediato a Mantenimiento para corregir los frenos y la fuga antes de operar.",
                    "C": "Saca la unidad de la programación de despacho del día y solicita revisión mecánica urgente del sistema de frenos.",
                    "D": "Reasigna los pedidos de esa ruta a otro camión disponible y envía la unidad observada al taller mecánico."
                }
            },
            14: {
                "enunciado": "En su relación con directores de operaciones y gerencias sobre presupuestos y flotas en empleos previos:",
                "opciones": {
                    "A": "He tenido divergencias técnicas sobre flotas o presupuestos, resolviéndolas con indicadores y acatando la directriz.",
                    "B": "Cuando una restricción presupuestaria limita el mantenimiento, priorizo las reparaciones críticas de seguridad y operatividad.",
                    "C": "Prefiero sustentar mis solicitudes de flota o repuestos con datos reales de uso para facilitar la decisión directiva.",
                    "D": "En todas las empresas donde laboré tuve directores y jefes absolutamente perfectos sin errores de juicio."
                }
            },
            15: {
                "enunciado": "Al auditar almacenamiento nota luminarias quemadas, suciedad en pisos y filtraciones sobre estibas:",
                "opciones": {
                    "A": "Ejecuta plan de mantenimiento: reubica mercancía en riesgo, gestiona reparaciones eléctricas/techos y coordina limpieza.",
                    "B": "Mueve de inmediato los bultos expuestos a filtraciones y coordina limpieza profunda y reparación de luminarias.",
                    "C": "Protege la mercancía en riesgo y reporta las filtraciones y fallas eléctricas para su reparación y aseo general.",
                    "D": "Organiza una jornada de orden, limpieza y reubicación de carga mientras se tramitan las reparaciones físicas."
                }
            },
            16: {
                "enunciado": "Un contratista externo ofrece facturar de más una reparación vehicular y repartirse la diferencia con usted:",
                "opciones": {
                    "A": "Rechaza rotundamente la propuesta ilícita, suspende al contratista del catálogo y reporta el fraude a Administración.",
                    "B": "Rechaza el ofrecimiento de inmediato y notifica a la Gerencia Administrativa para que evalúen retirar al contratista.",
                    "C": "Le indica que solo se pagan reparaciones reales cotizadas y reporta la propuesta irregular a la Gerencia General.",
                    "D": "Declina el trato con firmeza y deja constancia del intento de soborno ante Administración y Auditoría."
                }
            },
            17: {
                "enunciado": "Al regresar la fuerza de ventas con mercancía devuelta por clientes de rutas foráneas:",
                "opciones": {
                    "A": "Recibe con chequeo físico y de fechas, clasifica entre reingreso apto o merma y formaliza reporte con Ventas y Administración.",
                    "B": "Revisa el estado y vencimiento de cada bulto devuelto, separa lo apto de lo averiado y registra la recepción.",
                    "C": "Verifica cantidades y condiciones de la devolución junto a Almacén y emite el soporte para liquidación y nota de crédito.",
                    "D": "Coteja la mercancía devuelta contra la relación de ruta y clasifica su destino antes de ingresarla al inventario."
                }
            },
            18: {
                "enunciado": "Debe coordinar logística integral para técnicos especializados que trabajarán en la planta durante dos semanas:",
                "opciones": {
                    "A": "Gestiona hospedaje, alimentación, traslados internos y suministros para el personal técnico asegurando cumplimiento en plazo.",
                    "B": "Coordina alojamiento, comidas y acceso a las áreas de trabajo para que los técnicos puedan operar sin contratiempos.",
                    "C": "Prepara con anticipación los requerimientos de estadía, transporte y apoyo operativo para el equipo visitante.",
                    "D": "Verifica qué necesita el personal técnico durante las dos semanas y organiza la logística de apoyo con Administración."
                }
            },
            19: {
                "enunciado": "Sobre la reserva y confidencialidad de rutas comerciales, inventarios críticos y asignación de flotas:",
                "opciones": {
                    "A": "Comparto los horarios de despacho con las áreas involucradas para coordinar cargas y recepciones de forma ordenada.",
                    "B": "Jamás en toda mi vida he sentido la mínima curiosidad por mirar un dato ajeno ni comentar asuntos internos.",
                    "C": "Mantengo estricta reserva sobre movimiento de flotas, inventarios de valor y rutas para proteger personal y carga.",
                    "D": "Restrinjo la información de rutas y cargas críticas al personal autorizado para resguardar la seguridad operativa."
                }
            },
            20: {
                "enunciado": "La capacidad volumétrica de los camiones asignados no alcanza para cubrir toda la demanda de pedidos del día:",
                "opciones": {
                    "A": "Optimiza ruteo: reasigna pedidos por densidad geográfica, balancea peso en unidades y programa segunda vuelta eficiente.",
                    "B": "Prioriza despachar primero las rutas con mayor urgencia o volumen y programa una segunda vuelta con las unidades libres.",
                    "C": "Reorganiza la carga de los camiones disponibles para aprovechar al máximo el espacio y deja el remanente para segunda salida.",
                    "D": "Evalúa con Despacho qué pedidos pueden esperar 24 horas sin afectar al cliente y cubre el resto en las unidades."
                }
            },
            21: {
                "enunciado": "Observa que montacarguistas y operarios de picking circulan sin casco ni botas y usan celulares operando equipos:",
                "opciones": {
                    "A": "Interviene de inmediato, exige uso obligatorio de EPP, prohíbe celulares operando equipos y refuerza normas de seguridad.",
                    "B": "Detiene la maniobra, exige colocarse el equipo de protección y prohíbe el uso de celulares mientras operan o cargan.",
                    "C": "Llama la atención de inmediato a los operarios por seguridad y verifica que usen casco, botas y no manipulen celulares.",
                    "D": "Solicita cumplir las normas de seguridad en el acto y recuerda que operar sin EPP o con celular genera accidentes."
                }
            },
            22: {
                "enunciado": "Al cierre del mes debe presentar a Gerencia Administrativa el informe de almacén, flota y mantenimiento:",
                "opciones": {
                    "A": "Consolida efectividad de despacho, rotación de inventario, consumo de combustible, planta eléctrica y costos de flota.",
                    "B": "Presenta indicadores de despacho, novedades de inventario, consumo de combustible y resumen de reparaciones de flota.",
                    "C": "Entrega el reporte mensual con cumplimiento de rutas, estado del almacén y gastos de mantenimiento y combustible.",
                    "D": "Detalla el movimiento de carga, disponibilidad de unidades, uso de planta eléctrica y observaciones operativas."
                }
            },
            23: {
                "enunciado": "Detecta que choferes no entregan comprobantes de cobranza ni concilian con Administración dentro del lapso pautado:",
                "opciones": {
                    "A": "Apoya la gestión de cobros, coordina con Despacho la entrega formal de facturas y valores, y asegura liquidación en lapso.",
                    "B": "Exige a los choferes entregar facturas, cobros y soportes al retornar de ruta para cumplir el cierre administrativo.",
                    "C": "Coordina con Despacho y Cobranzas el control de entrega al regreso de cada camión para evitar retrasos de liquidación.",
                    "D": "Revisa qué rutas presentan retrasos en la liquidación y exige rendición oportuna al finalizar el recorrido."
                }
            },
            24: {
                "enunciado": "Sobre su autocontrol emocional ante reclamos subidos de tono de choferes o transportistas foráneos:",
                "opciones": {
                    "A": "Mantengo un tono firme y sereno explicando las normas de carga y seguridad para ordenar la atención sin escalar.",
                    "B": "He vivido momentos tensos con transportistas, pero mantengo compostura, educación y resuelvo con diálogo firme.",
                    "C": "Poseo una serenidad inalterable; absolutamente ningún conflicto laboral ni problema vial me ha molestado jamás.",
                    "D": "Escucho el reclamo sin alterarme, aclaro el motivo real de la demora y encauzo la solución de forma respetuosa."
                }
            },
            25: {
                "enunciado": "Un supervisor de ventas pide despachar mercancía sin orden de facturación formal, prometiendo facturar mañana temprano:",
                "opciones": {
                    "A": "Niega la salida de mercancía recordando que todo despacho exige orden formal validada y factura según manual.",
                    "B": "Le explica que sin factura o autorización formal emitida en sistema no puede autorizar la salida de productos.",
                    "C": "Retiene el despacho y solicita tramitar primero la facturación correspondiente antes de cargar la unidad.",
                    "D": "Le indica que consulte con Gerencia Administrativa o Facturación para emitir el documento antes de despachar."
                }
            },
            26: {
                "enunciado": "Al revisar camiones para transporte de alimentos nota que dos furgones tienen olores residuales y filtraciones de polvo:",
                "opciones": {
                    "A": "Detiene la carga, ordena lavado, desinfección y sellado de filtraciones, y asegura estándares sanitarios antes de cargar.",
                    "B": "No carga alimentos en esos dos furgones hasta que sean lavados, desinfectados y selladas las filtraciones.",
                    "C": "Envía las unidades a limpieza y sellado inmediato y reasigna los pedidos a otros camiones aptos para salir hoy.",
                    "D": "Verifica qué origina el olor y las filtraciones y ordena el acondicionamiento sanitario antes de recibir carga."
                }
            },
            27: {
                "enunciado": "Debe extender la jornada hasta las 9:00 p.m. para ejecutar el inventario rotativo de almacén y cuadre de flota:",
                "opciones": {
                    "A": "Lidera la jornada con energía y rigor, organiza cuadrillas de conteo, garantiza cena y transporte y entrega balance.",
                    "B": "Coordina los equipos de conteo físico, asegura alimentación y retorno seguro del personal y supervisa hasta cuadrar.",
                    "C": "Organiza las zonas de inventario para avanzar con orden, gestiona apoyo logístico nocturno y cierra el balance.",
                    "D": "Acompaña la jornada extraordinaria distribuyendo tareas de conteo y verificando el cuadre final con el equipo."
                }
            },
            28: {
                "enunciado": "Al coordinar la salida de camiones de ruta a primera hora de la mañana en el andén:",
                "opciones": {
                    "A": "Supervisa check-list de cada unidad (frenos, fluidos, luces), verifica documentación legal, constata estiba y da salida.",
                    "B": "Verifica que los check-lists estén firmados, la documentación completa y la carga asegurada antes de autorizar salida.",
                    "C": "Revisa en el andén las condiciones básicas de las unidades, las guías y el cierre del furgón al momento de despachar.",
                    "D": "Coordina con Despacho que todas las unidades cumplan revisión previa y papeles en regla antes de arrancar a ruta."
                }
            },
            29: {
                "enunciado": "En su relación con otros supervisores cuando felicitan o premian a alguien por su gestión:",
                "opciones": {
                    "A": "Jamás en toda mi vida profesional he sentido el menor recelo, envidia o disconformidad cuando premian a otro líder.",
                    "B": "A veces siento sana emulación o deseo de destacar, enfocándome en trabajar con orden, seguridad y cero mermas.",
                    "C": "Considero que el trabajo de logística y almacén a veces pasa desapercibido cuando no ocurren fallas graves.",
                    "D": "Me concentro estrictamente en la operatividad y seguridad de mi área sin comparar mi reconocimiento con otros."
                }
            },
            30: {
                "enunciado": "Presidencia le pide auditar en reserva el patio de maniobras por sospechas de extracción irregular de combustible y repuestos:",
                "opciones": {
                    "A": "Ejecuta auditoría con sigilo: inspecciona tanques, contrasta kilometrajes, audita seriales y reporta a Presidencia.",
                    "B": "Revisa los registros de combustible, kilometrajes y seriales de baterías/cauchos de forma reservada e informa a Presidencia.",
                    "C": "Realiza inspección discreta de unidades, tanques y repuestos en el patio y entrega el reporte directo a Presidencia.",
                    "D": "Coteja consumos y salidas de repuestos en reserva y eleva los hallazgos verificados exclusivamente a Presidencia."
                }
            }
        }
    },

    # =========================================================================
    # 27. VIGILANTE / SEGURIDAD INTEGRAL Y CONTROL DE ACCESOS (CJS-VIG) - VERSIÓN EXIGENTE (0-3 PTS)
    # =========================================================================
    "27_VIGILANTE": {
        "codigo": "CJS-VIG",
        "titulo": "EVALUACIÓN PSICOTÉCNICA EN SEGURIDAD INTEGRAL Y CONTROL DE ACCESOS",
        "instrucciones": "Lea con atención cada situación de resguardo, inspección en garita y rondas de seguridad. Marque con una equis [ X ] una sola opción (A, B, C o D) por pregunta. Todas las alternativas representan formas reales de actuar; elija la que mejor refleje su criterio habitual. Dispone de 45 minutos.",
        "preguntas": {
            1: {
                "enunciado": "Al salir a las 5:00 p.m., un trabajador de almacén lleva una caja de herramientas de la empresa en su morral sin pase ni factura:",
                "opciones": {
                    "A": "Le pide esperar en garita mientras llama al Jefe de Almacén para confirmar si le autorizó llevar esa herramienta.",
                    "B": "Le indica que sin pase de salida firmado no puede retirar herramientas de la empresa y le solicita tramitarlo.",
                    "C": "Frena la salida, solicita soporte o factura reglamentaria, retiene la herramienta en custodia y reporta al supervisor.",
                    "D": "Registra el detalle de la herramienta en el libro de control y le pide que traiga el pase firmado al día siguiente."
                }
            },
            2: {
                "enunciado": "Al iniciar su guardia a las 7:00 a.m. debe recibir el puesto junto al vigilante del turno saliente:",
                "opciones": {
                    "A": "Revisa el libro de novedades, recibe las llaves y consignas verbales y hace un recorrido rápido por la entrada.",
                    "B": "Realiza recorrido físico por áreas asignadas, efectúa inventario externo de vehículos/activos y recibe novedades por escrito.",
                    "C": "Verifica que no haya novedades pendientes en el libro, recibe el llavero y comienza el control en garita.",
                    "D": "Recorre el perímetro junto al relevo saliente para constatar candados y accesos antes de firmar la entrega."
                }
            },
            3: {
                "enunciado": "En ronda nocturna por el almacén detecta olor a quemado y chispas en la brequera principal del tablero de luces:",
                "opciones": {
                    "A": "Aísla la zona, baja el corte con equipo dieléctrico, usa el extintor adecuado si hay llama y reporta de inmediato.",
                    "B": "Baja el interruptor general del circuito afectado si es seguro hacerlo y avisa de inmediato a mantenimiento y supervisor.",
                    "C": "Mantiene distancia preventiva, verifica si hay humo o llama y comunica la emergencia eléctrica por radio y teléfono.",
                    "D": "Corta la energía del tablero de iluminación y permanece vigilante con extintor a mano hasta que llegue apoyo."
                }
            },
            4: {
                "enunciado": "Respecto a su desempeño y atención durante turnos largos de guardia y rondas nocturnas a pie:",
                "opciones": {
                    "A": "En turnos nocturnos largos alterno rondas constantes con pausas breves en garita para mantener la alerta visual.",
                    "B": "He sentido fatiga o monotonía en turnos largos, pero mantengo alerta visual, porte del uniforme y reglamento.",
                    "C": "Jamás en toda mi vida he sentido sueño, cansancio ni pestañeado un segundo durante una guardia nocturna.",
                    "D": "Prefiero mantener las rondas a horarios fijos regulares para no descuidar el control de acceso en garita."
                }
            },
            5: {
                "enunciado": "Son las 5:00 p.m. (fin de su guardia), pero el vigilante del turno entrante aún no llega a la garita principal:",
                "opciones": {
                    "A": "Permanece en el puesto sin abandonarlo, reporta el retraso al supervisor a cargo y espera la entrega formal con el relevo.",
                    "B": "Llama al supervisor de seguridad para informar la tardanza del relevo y continúa cubriendo el puesto hasta que llegue.",
                    "C": "Mantiene el portón asegurado y la garita atendida mientras contacta al compañero entrante para saber en cuánto llega.",
                    "D": "Informa al supervisor que extenderá la guardia a la espera del relevo y anota la hora real de llegada en el libro."
                }
            },
            6: {
                "enunciado": "Llega un proveedor en su vehículo particular pidiendo ingresar al estacionamiento interno para reunirse con Ventas:",
                "opciones": {
                    "A": "Solicita identificación, confirma la cita con Ventas, registra datos en libro de visitas/vehículos, revisa maleta y da pase.",
                    "B": "Pide cédula, verifica con el área de Ventas que lo esperan, anota el ingreso en el libro y le indica dónde estacionar.",
                    "C": "Registra sus datos y placa en la entrada, verifica la cita y le solicita mostrar el interior del vehículo antes de pasar.",
                    "D": "Confirma primero la autorización de ingreso con Ventas y luego registra al visitante y su vehículo en el control."
                }
            },
            7: {
                "enunciado": "Al cerrar las oficinas administrativas a las 6:00 p.m. debe realizar la verificación final de las instalaciones:",
                "opciones": {
                    "A": "Recorre todas las áreas, verifica ventanas, puertas y accesos cerrados, apaga luces innecesarias y asegura candados.",
                    "B": "Revisa que las puertas principales y ventanas estén cerradas, apaga luces de pasillos y anota el cierre en el libro.",
                    "C": "Camina las oficinas verificando accesos y equipos apagados y comprueba que los candados externos queden asegurados.",
                    "D": "Coteja área por área que no quede personal dentro ni puertas abiertas antes de asegurar el perímetro nocturno."
                }
            },
            8: {
                "enunciado": "Son las 4:50 p.m. y el chofer de una gandola foránea exige salir rápido negándose a que le revisen la batea:",
                "opciones": {
                    "A": "Mantiene compostura y autoridad preventiva: niega abrir el portón hasta realizar revisión selectiva contra factura.",
                    "B": "Le explica con firmeza que la inspección de salida es obligatoria por norma y le pide abrir la compuerta para verificar.",
                    "C": "Mantiene el portón cerrado y notifica al supervisor de turno que el chofer se niega a la revisión de salida.",
                    "D": "Revisa los documentos y la factura y le indica que para liberar el paso debe permitir verificar la carga."
                }
            },
            9: {
                "enunciado": "Sobre la puntualidad y el registro riguroso de entradas, salidas y novedades en el libro de control:",
                "opciones": {
                    "A": "Jamás en ninguno de mis empleos anteriores he llegado un segundo tarde ni omitido anotar una placa en el libro.",
                    "B": "Anoto los ingresos y salidas de vehículos y visitantes y reporto cualquier novedad relevante al finalizar el turno.",
                    "C": "Registro rigurosamente ingresos y egresos de personas y vehículos, cumpliendo horarios y protocolos de seguridad.",
                    "D": "Llevo el control de visitas y salidas con detalle y verifico que no queden espacios en blanco en el libro."
                }
            },
            10: {
                "enunciado": "Un empleado de ventas amigo suyo le pide guardar un paquete en la garita sin revisarlo hasta que pase recogiéndolo:",
                "opciones": {
                    "A": "Rechaza la petición con respeto, recuerda que el reglamento prohíbe excepciones personales y exige revisión y pase.",
                    "B": "Le explica con cortesía que por norma de seguridad no puede guardar paquetes sin revisar ni sin pase registrado.",
                    "C": "Le indica que si desea dejar algo en garita debe revisarse y anotarse en el libro de control como cualquier paquete.",
                    "D": "Le aclara que por confianza y amistad debe ser el primero en respetar las normas de control de la garita."
                }
            },
            11: {
                "enunciado": "Al realizar la revisión selectiva de salida a un camión de reparto de la empresa:",
                "opciones": {
                    "A": "Solicita facturas y guías, abre compuerta, verifica coincidencia de bultos y ausencia de objetos no autorizados y firma.",
                    "B": "Revisa las facturas y guías de despacho, inspecciona la carga en la batea y registra la salida en el control.",
                    "C": "Coteja la mercancía visible contra la factura, verifica precintos o cierre y autoriza la salida anotando en el libro.",
                    "D": "Pide los documentos de despacho, revisa el furgón y comprueba que todo coincida antes de abrir el portón."
                }
            },
            12: {
                "enunciado": "Sobre el resguardo del llavero central de los vehículos de la compañía bajo su custodia:",
                "opciones": {
                    "A": "Mantengo las llaves bajo llave en el tablero de garita y las entrego solo a personal autorizado previa firma.",
                    "B": "Guardo las llaves en el tablero de seguridad de garita y las entrego únicamente al chofer asignado con su registro.",
                    "C": "Mantengo las llaves controladas en garita y verifico la autorización correspondiente antes de entregar cualquiera.",
                    "D": "Aseguro el llavero en su puesto y anoto cada entrega y devolución de llaves en el libro de control vehicular."
                }
            },
            13: {
                "enunciado": "En ronda de madrugada observa a dos personas sospechosas merodeando cerca de la cerca trasera de la planta:",
                "opciones": {
                    "A": "Activa protocolo: ilumina la zona, mantiene distancia de resguardo, alerta por radio a base y avisa a cuerpos policiales.",
                    "B": "Ilumina el perímetro desde zona segura, reporta de inmediato por radio al supervisor y alerta a las autoridades.",
                    "C": "Observa con precaución sin exponerse, notifica a la base y mantiene vigilancia activa hasta recibir apoyo.",
                    "D": "Informa de inmediato la presencia sospechosa a la supervisión y a la policía manteniendo resguardo en el área."
                }
            },
            14: {
                "enunciado": "En su relación con supervisores de seguridad frente a observaciones sobre accesos o rondas en empleos previos:",
                "opciones": {
                    "A": "He recibido observaciones sobre demoras en accesos, aceptando la corrección, optimizando atención y respetando mando.",
                    "B": "Cuando un supervisor señala un detalle en la ronda o garita, lo corrijo de inmediato para cumplir la consigna.",
                    "C": "Prefiero que me indiquen las consignas del puesto y ejecutarlas con orden sin descuidar los accesos.",
                    "D": "En todas las empresas donde laboré tuve supervisores de seguridad absolutamente perfectos sin observaciones."
                }
            },
            15: {
                "enunciado": "Al registrar la entrada del personal obrero en el portón a las 7:00 a.m.:",
                "opciones": {
                    "A": "Registro la hora real de ingreso, verifico carnet y uniforme y reporto tardanzas con objetividad a Talento Humano.",
                    "B": "Controlo el acceso verificando uniforme y carnet y anoto las llegadas tarde en el reporte para Talento Humano.",
                    "C": "Verifico que el personal ingrese identificado y uniformado y registro cualquier novedad de horario en el control.",
                    "D": "Registro la asistencia en el portón con puntualidad y reporto las novedades de ingreso al final de la mañana."
                }
            },
            16: {
                "enunciado": "Un directivo sale en su vehículo a las 8:00 p.m. y pide dejar los portones abiertos porque regresa en 10 minutos:",
                "opciones": {
                    "A": "Cierra y asegura los portones apenas sale el directivo y permanece atento para abrir nuevamente cuando regrese.",
                    "B": "Le indica con respeto que por seguridad debe cerrar el portón al salir y que estará pendiente para abrirle al volver.",
                    "C": "Asegura el acceso inmediatamente después de su salida para mantener el perímetro cerrado y abre al escuchar su llegada.",
                    "D": "Cierra el portón por protocolo de seguridad nocturna y permanece atento en garita para su retorno en 10 minutos."
                }
            },
            17: {
                "enunciado": "Al recorrer el área de talleres y andenes de carga durante la guardia nocturna:",
                "opciones": {
                    "A": "Verifica que no haya herramientas abandonadas, revisa equipos encendidos sin uso, previene incendios y anota en libro.",
                    "B": "Inspecciona el taller y andenes comprobando que no queden luces o equipos encendidos ni riesgos de incendio.",
                    "C": "Recorre las áreas verificando cierres, ausencia de herramientas sueltas y condiciones seguras y reporta novedades.",
                    "D": "Revisa el perímetro interno de talleres y andenes para detectar fugas, chispas o accesos mal asegurados."
                }
            },
            18: {
                "enunciado": "Un transportista pide quedarse a dormir dentro de su camión en el patio sin tener orden de estancia de Logística:",
                "opciones": {
                    "A": "Verifica con el supervisor de guardia si hay autorización; si no la hay, niega permanencia según norma y orienta.",
                    "B": "Le indica que sin autorización de Logística no puede pernoctar en el patio y consulta con el supervisor si aplica excepción.",
                    "C": "Le explica que el reglamento interno no permite pernoctar sin orden de estancia y le sugiere buscar zona externa segura.",
                    "D": "Verifica en el registro de patio si tiene estancia autorizada y, de no figurar, le niega la permanencia por norma."
                }
            },
            19: {
                "enunciado": "Sobre la honradez y custodia de celulares, dinero u objetos olvidados en garita o accesos:",
                "opciones": {
                    "A": "Si encuentro un objeto o dinero olvidado en la garita, lo resguardo y lo entrego al supervisor o a su dueño al ubicarlo.",
                    "B": "Jamás en toda mi vida he sentido la mínima curiosidad por mirar un bolso ajeno ni tomar algo que no sea mío.",
                    "C": "Resguardo con estricta integridad cualquier pertenencia u objeto extraviado, registrándolo y entregándolo a Gerencia o dueño.",
                    "D": "Guardo cualquier objeto hallado en lugar seguro de garita, lo anoto en el libro y lo entrego a la administración."
                }
            },
            20: {
                "enunciado": "Al entrar a su turno nota que el candado de la puerta trasera de un depósito secundario está forzado:",
                "opciones": {
                    "A": "No altera la escena, asegura el perímetro exterior, avisa de inmediato al supervisor de seguridad y levanta minuta con fotos.",
                    "B": "Evita manipular la puerta o el candado, mantiene vigilancia en el área y notifica de inmediato a Seguridad y Gerencia.",
                    "C": "Asegura la zona sin tocar el candado forzado, reporta de urgencia al supervisor y deja constancia en el libro.",
                    "D": "Aísla el acceso para evitar que entren personas, avisa al supervisor de guardia y documenta el hallazgo con fotos."
                }
            },
            21: {
                "enunciado": "Al controlar el ingreso de un camión cisterna o de carga pesada a las instalaciones:",
                "opciones": {
                    "A": "Solicita guía de despacho, verifica placa y chofer, hace colocar cuñas de seguridad, inspecciona unidad y guía al andén.",
                    "B": "Verifica identidad del conductor, placa y documentación de ingreso y guía la unidad hacia la zona asignada con precaución.",
                    "C": "Revisa los documentos de transporte, constata placa y chofer y verifica que se coloquen cuñas al estacionar.",
                    "D": "Solicita guía, verifica datos de unidad y conductor y supervisa que el ingreso se realice bajo normas de seguridad."
                }
            },
            22: {
                "enunciado": "En garita ocurre una falla eléctrica en oficinas y el supervisor pide cambiar la brequera del circuito de cómputo:",
                "opciones": {
                    "A": "Realiza el cambio con herramientas aisladas, verifica amperaje del circuito, baja interruptor principal y prueba.",
                    "B": "Baja el interruptor principal antes de intervenir, usa herramientas aisladas y verifica que la brequera sea del amperaje correcto.",
                    "C": "Verifica que el circuito esté sin energía, coloca la brequera adecuada con herramientas aisladas y prueba con cuidado.",
                    "D": "Desenergiza el tablero, reemplaza la brequera usando protección y herramientas aisladas y comprueba el funcionamiento."
                }
            },
            23: {
                "enunciado": "Al entregar el turno de vigilancia al compañero que entra en el relevo:",
                "opciones": {
                    "A": "Hace recorrido conjunto por instalaciones, entrega llavero completo, revisa inventario externo y asienta novedades.",
                    "B": "Entrega el llavero, revisa el libro de novedades con el relevo y recorre juntos los puntos principales del puesto.",
                    "C": "Informa verbalmente y por escrito las novedades del turno, entrega llaves y constata el estado del puesto con el relevo.",
                    "D": "Hace entrega formal del puesto, llaves y libro de control verificando que todo quede claro para el nuevo turno."
                }
            },
            24: {
                "enunciado": "Sobre su autocontrol emocional ante empleados o choferes que se oponen a la revisión de salida:",
                "opciones": {
                    "A": "Mantengo un tono firme y sereno recordando que la revisión de salida es una norma obligatoria de la empresa.",
                    "B": "He enfrentado trabajadores molestos ante revisiones, pero mantengo compostura, educación y firmeza en la norma.",
                    "C": "Poseo una paz mental inalterable; absolutamente ninguna ofensa, insulto ni amenaza me ha molestado jamás.",
                    "D": "Evito responder a provocaciones, mantengo la calma y sostengo la revisión reglamentaria con apoyo de supervisión."
                }
            },
            25: {
                "enunciado": "Un empleado pide salir 2 horas antes de su horario sin pase de salida firmado por su supervisor:",
                "opciones": {
                    "A": "Niega la salida sin pase firmado por jefatura autorizada, explicando que toda salida anticipada requiere soporte.",
                    "B": "Le indica con respeto que sin el pase firmado por su supervisor no puede autorizar la salida antes de hora.",
                    "C": "Le pide que solicite la firma de su supervisor o de Talento Humano antes de retirarse de las instalaciones.",
                    "D": "Le aclara que por reglamento interno la garita exige pase firmado y no puede permitir salidas sin ese respaldo."
                }
            },
            26: {
                "enunciado": "Durante la noche suena la alarma contra intrusos en el área del depósito de materias primas:",
                "opciones": {
                    "A": "Acude con linterna y protección con precaución, verifica si es falsa alarma o intrusión real y reporta a base.",
                    "B": "Se dirige al área con linterna y cautela, revisa el perímetro y comunica de inmediato a la base o supervisor.",
                    "C": "Alerta por radio la activación de la alarma y se aproxima con linterna y resguardo para verificar lo ocurrido.",
                    "D": "Verifica con precaución en el depósito qué activó la alarma y reporta de inmediato si hay movimiento o anomalía."
                }
            },
            27: {
                "enunciado": "El relevo nocturno sufre un percance vial y debe extender su guardia 3 horas mientras llega el compañero:",
                "opciones": {
                    "A": "Asume la extensión con compromiso y deber, mantiene resguardo de instalaciones y hace entrega formal al llegar relevo.",
                    "B": "Cubre las 3 horas adicionales manteniendo el puesto atento y reporta la extensión al supervisor hasta que llegue el relevo.",
                    "C": "Permanece en guardia sin descuidar garita ni rondas y realiza la entrega regular cuando arribe el compañero.",
                    "D": "Avisa al supervisor que continuará cubriendo el turno hasta la llegada del relevo y entrega el puesto formalmente."
                }
            },
            28: {
                "enunciado": "Sobre el mantenimiento y orden de la garita y equipos de dotación (linterna, radio, libros, botiquín):",
                "opciones": {
                    "A": "Mantengo limpio y en orden el equipo y puesto, reporto fallas técnicas y aseguro baterías de radios y linternas cargadas.",
                    "B": "Mantengo la garita limpia y ordenada y verifico que radios, linternas y botiquín estén operativos y cargados.",
                    "C": "Cuido los equipos asignados, mantengo el área de trabajo aseada y reporto cualquier daño o falta de carga.",
                    "D": "Dejo la garita en orden al terminar y reviso que los equipos de comunicación e iluminación queden en buen estado."
                }
            },
            29: {
                "enunciado": "En su relación con otros vigilantes cuando felicitan a un compañero por disciplina o prevención:",
                "opciones": {
                    "A": "Jamás en toda mi vida laboral he sentido el menor recelo, molestia ni envidia cuando felicitan a otro vigilante.",
                    "B": "A veces siento sana emulación o deseo de destacar, enfocándome en mantener mi área segura y sin pérdidas.",
                    "C": "Considero que el trabajo de vigilancia a veces se valora más cuando se detecta una falla que en la prevención diaria.",
                    "D": "Me concentro estrictamente en cumplir mis rondas y controles sin comparar mi reconocimiento con el de otros."
                }
            },
            30: {
                "enunciado": "Gerencia le pide monitorear en reserva salidas de carga ante sospechas de complicidad en fugas de producto:",
                "opciones": {
                    "A": "Ejecuta vigilancia con sigilo: inspecciona salidas, coteja facturas vs. carga física, anota fallas y reporta a Gerencia.",
                    "B": "Revisa detalladamente las salidas y documentos de carga en reserva y entrega el informe de hallazgos solo a Gerencia.",
                    "C": "Verifica con discreción facturas vs. bultos al egresar y reporta cualquier irregularidad directamente a Gerencia.",
                    "D": "Coteja en reserva salidas de unidades, guías y novedades y presenta el reporte confidencial a la Gerencia."
                }
            }
        }
    }
}

def obtener_datos_test(perfil_key):
    """Retorna la configuración y preguntas de un perfil desde BANCO_PREGUNTAS."""
    return BANCO_PREGUNTAS.get(perfil_key, {})


def obtener_datos_test(perfil_key):
    """Retorna la configuración y preguntas de un perfil desde BANCO_PREGUNTAS."""
    return BANCO_PREGUNTAS.get(perfil_key, {})


def calificar_respuestas_aspirante(perfil, respuestas, catalogo=None):
    """Califica las respuestas (0-3 pts) de un aspirante para un perfil dado."""
    if catalogo is None:
        try:
            from core.profiles_data import CATALOGO_PERFILES as catalogo
        except ImportError:
            catalogo = {}

    datos_perfil = catalogo.get(perfil, {})
    claves = datos_perfil.get("claves", {})
    sinceridad_cfg = datos_perfil.get("sinceridad", {})
    alertas_cfg = set(str(c).strip().upper() for c in datos_perfil.get("alertas_rojas", []))

    puntos_obtenidos = 0
    puntaje_maximo = 0
    trampas = 0
    alertas_detectadas = []
    detalle_preguntas = {}

    for num_preg in range(1, 31):
        pesos = claves.get(num_preg, {"A": 0, "B": 0, "C": 0, "D": 0})
        max_item = max(pesos.values()) if pesos else 3
        puntaje_maximo += max_item

        resp = respuestas.get(num_preg)
        if resp is None:
            resp = respuestas.get(str(num_preg))

        letra = str(resp).strip().upper() if resp is not None else ""
        pts = pesos.get(letra, 0)
        puntos_obtenidos += pts

        codigo_alerta = f"{num_preg}{letra}"
        if letra and codigo_alerta in alertas_cfg:
            alertas_detectadas.append(codigo_alerta)

        cfg_sinc = sinceridad_cfg.get(num_preg) or sinceridad_cfg.get(str(num_preg))
        if isinstance(cfg_sinc, dict) and letra == str(cfg_sinc.get("trampa", "")).strip().upper():
            trampas += 1

        detalle_preguntas[num_preg] = {
            "respuesta": letra or None,
            "puntos": pts,
            "maximo": max_item,
            "alerta_roja": bool(letra and codigo_alerta in alertas_cfg),
        }

    puntaje_total = round((puntos_obtenidos / puntaje_maximo) * 100, 2) if puntaje_maximo > 0 else 0.0

    return {
        "perfil": perfil,
        "puntos_obtenidos": puntos_obtenidos,
        "puntaje_maximo": puntaje_maximo,
        "puntaje_total": puntaje_total,
        "trampas": trampas,
        "distorsion": trampas >= 2,
        "alertas_rojas": alertas_detectadas,
        "alerta_roja": len(alertas_detectadas) > 0,
        "detalle_preguntas": detalle_preguntas,
    }