# -*- coding: utf-8 -*-
"""Contenido del sitio Forza Legal. Todo el texto vive aquí para editarlo sin tocar el diseño."""

SITE = "https://forzalegal.cl"
WA_NUM = "56989640359"
PHONE_TXT = "+56 9 8964 0359"
EMAIL = "contacto@forzalegal.cl"  # correo sugerido: hay que crearlo
IG = "https://instagram.com/forzalegal"
PHOTO = "https://forzalegal.cl/wp-content/uploads/2026/10/abogada.webp"

SERVICES = [
  dict(
    slug="fraude-bancario", icon="bank", name="Fraude bancario",
    card="Cargos que no reconoces, transferencias por phishing o el banco que se niega a devolver tu dinero.",
    title="Abogada fraude bancario en Santiago | Ley 20.009 | Forza Legal",
    desc="¿El banco no te devuelve el dinero tras un fraude? Abogada especialista en Ley 20.009: reclamos, recursos de protección y defensa cuando el banco te demanda por culpa grave.",
    h1="Fraude bancario: recupera tu dinero cuando el banco dice que no",
    intro="Te vaciaron la cuenta con un llamado, un SMS o un enlace falso, y ahora el banco dice que fue tu culpa. La ley te protege más de lo que el banco te cuenta.",
    situations=[
      "Transferencias o compras que no hiciste (phishing, llamadas falsas, SIM swap).",
      "El banco rechazó tu reclamo o no te devolvió el dinero en el plazo legal.",
      "El banco te demandó en el Juzgado de Policía Local alegando que actuaste con culpa grave.",
      "Te siguen cobrando un crédito o avance que tomaron los estafadores a tu nombre.",
    ],
    how=[
      ("Revisamos tu reclamo", "Vemos si el aviso, la denuncia y la declaración jurada se hicieron bien y a tiempo, porque de eso depende todo lo demás."),
      ("Exigimos la restitución", "Si el banco no cumplió los plazos de la Ley 20.009, lo hacemos cumplir con un recurso de protección o la acción que corresponda."),
      ("Te defendemos si demandan", "Si el banco alega culpa grave, la carga de probarla es suya. Preparamos tu defensa con la jurisprudencia más reciente."),
      ("Reclamamos los perjuicios", "Cuando corresponde, demandamos indemnización por los daños y el daño moral."),
    ],
    deadline="<b>Plazos que importan.</b> Desde que das aviso al banco tienes <b>30 días hábiles</b> para reclamar las operaciones que no reconoces. Hoy el reclamo debe ir acompañado de la denuncia y una declaración jurada, y el banco tiene <b>10 días hábiles</b> para restituir hasta 35 UF (15 si fueron giros en cajero o avances en efectivo) y 7 días hábiles adicionales para el monto que exceda. Los plazos dependen de la fecha del fraude: confírmalos en la primera sesión.",
    faqs=[
      ("¿El banco puede negarse a devolverme el dinero?", "Solo en los casos y con el procedimiento que fija la Ley 20.009. Si estima que hubo dolo o culpa grave del cliente, debe probarlo ante un tribunal; no basta con que lo diga en una carta."),
      ("¿Qué es la culpa grave?", "Es un descuido muy grosero, mucho más que un error. Los tribunales han rechazado varias demandas de bancos porque hacer clic en un enlace bien imitado no siempre lo es."),
      ("Ya pasaron varias semanas, ¿todavía puedo hacer algo?", "Probablemente sí. Hay acciones con plazos distintos (reclamo, recurso de protección, demanda). Escríbeme con las fechas y te digo qué opciones siguen abiertas."),
      ("¿Cuánto cuesta?", "La primera sesión tiene un valor fijo y en ella sales con un diagnóstico y una propuesta de honorarios por escrito, sin sorpresas."),
    ],
    blog="culpa-grave-fraude-bancario",
    proof=[
      ("Corte Suprema rechaza demanda de banco contra cliente víctima de transferencias fraudulentas (oct. 2026)", "https://www.diarioconstitucional.cl/2026/10/15/demanda-de-banco-contra-cliente-victima-de-transferencias-fraudulentas-se-rechaza-por-corte-suprema/"),
      ("Corte de Santiago rechaza demanda de banco contra cliente víctima de fraude (oct. 2026)", "https://www.pjud.cl/prensa-y-comunicaciones/noticias-del-poder-judicial/149665"),
      ("Corte de Santiago rechaza demanda de Banco de Chile contra cliente víctima de fraude informático (nov. 2026)", "https://www.diarioconstitucional.cl/judicial/corte-de-santiago-rechaza-demanda-de-banco-de-chile-contra-cliente-victima-de-fraude-informatico"),
    ],
  ),
  dict(
    slug="licencia-medica-rechazada", icon="doc", name="Licencias médicas rechazadas", new=True,
    card="Te rechazaron o redujeron la licencia y te descontaron el sueldo. Reclamamos ante COMPIN y SUSESO.",
    title="Licencia médica rechazada: abogada para reclamar ante COMPIN y SUSESO | Forza Legal",
    desc="¿Te rechazaron la licencia médica? Abogada que prepara y presenta tu reclamo ante COMPIN, Isapre y SUSESO, y te defiende si te descuentan el sueldo. Primera sesión online.",
    h1="Te rechazaron la licencia médica. Esa no siempre es la última palabra",
    intro="Un rechazo de COMPIN o de tu Isapre no es definitivo. Hay recursos con plazos cortos, y un reclamo bien fundamentado cambia el resultado.",
    situations=[
      "COMPIN o la Isapre rechazó o redujo tu licencia (reposo injustificado, fuera de plazo, diagnóstico irrecuperable u otro motivo).",
      "Te descontaron días de sueldo o no te pagaron el subsidio por incapacidad laboral.",
      "Ya reclamaste y te volvieron a rechazar.",
      "Eres funcionario público y el rechazo te afecta en un sumario o en una declaración de salud incompatible.",
    ],
    how=[
      ("Leemos la resolución", "El motivo del rechazo define la vía y los documentos que necesitas. Partimos por ahí."),
      ("Armamos el expediente", "Informes del médico tratante, exámenes y antecedentes que respondan exactamente a lo que objetó la COMPIN o la Isapre."),
      ("Presentamos el reclamo", "Reposición ante COMPIN y, si hace falta, apelación ante la SUSESO, con argumentos médicos y jurídicos."),
      ("Recuperamos lo descontado", "Si la licencia se autoriza, gestionamos el pago del subsidio y la devolución de lo descontado."),
    ],
    deadline="<b>El plazo corre desde que te notifican.</b> Si eres de Isapre y te rechazó la licencia, tienes <b>15 días hábiles</b> para reclamar ante la COMPIN. Si eres de Fonasa, primero se pide reconsideración a la misma COMPIN y luego se apela a la SUSESO. No dejes pasar los días.",
    faqs=[
      ("¿Necesito abogado para reclamar una licencia?", "No es obligatorio, pero muchos reclamos se pierden por no responder al motivo exacto del rechazo o por falta de antecedentes. Un reclamo bien armado tiene mucha más probabilidad de éxito."),
      ("¿Me pueden descontar el sueldo si me rechazan la licencia?", "El empleador puede descontar los días no autorizados, pero si la licencia se aprueba después, corresponde pagar el subsidio. Revisamos tu caso para recuperar lo descontado."),
      ("Soy de Fonasa, ¿a quién reclamo?", "Primero a la COMPIN mediante un recurso de reposición. Si lo vuelve a rechazar, se apela a la SUSESO."),
      ("¿Atiendes casos de regiones?", "Sí. Todo el trámite se puede hacer en línea, así que atiendo en todo Chile."),
    ],
    blog="licencia-medica-rechazada-pasos-y-plazos",
  ),
  dict(
    slug="sumario-administrativo", icon="shield", name="Sumarios administrativos y Ley Karin",
    card="Defensa de funcionarios públicos en sumarios, investigaciones sumarias y denuncias por Ley Karin.",
    title="Abogada sumario administrativo y Ley Karin | Defensa de funcionarios | Forza Legal",
    desc="Abogada con 8 años en el sector público. Defensa en sumarios administrativos, investigaciones sumarias, descargos, recursos ante Contraloría y denuncias por Ley Karin.",
    h1="Te notificaron un sumario. Los primeros días son los que más importan",
    intro="Trabajé más de 8 años dentro del sector público. Conozco cómo se instruye un sumario por dentro y dónde suelen estar los errores que permiten defenderte.",
    situations=[
      "Te notificaron un sumario administrativo o una investigación sumaria.",
      "Te formularon cargos y tienes que presentar descargos.",
      "Te aplicaron una medida disciplinaria que consideras injusta o desproporcionada.",
      "Eres denunciante o denunciado en un procedimiento por Ley Karin (acoso laboral, sexual o violencia en el trabajo).",
    ],
    how=[
      ("Revisamos el expediente", "Plazos, notificaciones, imparcialidad del fiscal y pruebas: los vicios de procedimiento pueden anular el sumario."),
      ("Preparamos los descargos", "Una respuesta escrita que se haga cargo de cada cargo, con prueba y testigos."),
      ("Recurrimos la sanción", "Recursos administrativos y reclamo ante la Contraloría General de la República; si corresponde, acciones judiciales."),
      ("Te acompañamos en Ley Karin", "Asesoría a denunciantes y a denunciados, cuidando el debido proceso y tu salud."),
    ],
    deadline="<b>Los plazos de un sumario son breves y se cuentan en días hábiles.</b> Una vez formulados los cargos, el plazo para presentar descargos es corto. Escríbeme apenas te notifiquen, no cuando estés por vencer.",
    faqs=[
      ("¿Puedo tener abogado en un sumario?", "Sí. Tienes derecho a defensa desde el inicio y conviene contar con ella antes de declarar."),
      ("¿Qué pasa si no presento descargos?", "El sumario sigue adelante y el fiscal resuelve con lo que tiene. Es la principal oportunidad para defenderte."),
      ("¿Se puede reclamar a la Contraloría?", "Sí, existe un reclamo ante la Contraloría por vicios de legalidad en el procedimiento o en la sanción."),
      ("¿Atiendes a funcionarios de municipalidades y servicios de salud?", "Sí, a funcionarios de la administración central, municipalidades, servicios de salud y universidades estatales."),
    ],
    blog=None,
  ),
  dict(
    slug="funcionarios-de-la-salud", icon="heart", name="Médicos y funcionarios de la salud",
    card="Sumarios, becas, multas, salud incompatible e incentivo al retiro para profesionales de la salud.",
    title="Abogada para médicos y funcionarios de la salud | Sumarios, becas y salud incompatible | Forza Legal",
    desc="Asesoría legal para médicos y personal de salud: sumarios, conflictos de becas y devolución de multas, declaración de salud incompatible e incentivo al retiro.",
    h1="Asesoría legal para médicos y funcionarios de la salud",
    intro="El sector salud tiene reglas propias: becas con obligaciones de retorno, sumarios por eventos clínicos, licencias largas y retiros con incentivo. Las conozco.",
    situations=[
      "Sumarios administrativos por eventos clínicos o reclamos de pacientes.",
      "Conflictos por becas de especialidad, devolución de montos o multas.",
      "Declaración de salud incompatible por licencias médicas prolongadas.",
      "Dudas o conflictos con el incentivo al retiro.",
    ],
    how=[
      ("Entendemos tu contexto", "Tu cargo, tu servicio de salud y lo que está en juego para tu carrera."),
      ("Definimos la estrategia", "Defensa en el procedimiento, negociación o recurso, según lo que más te convenga."),
      ("Actuamos a tiempo", "Escritos, descargos y recursos dentro de plazo."),
      ("Te acompañamos", "Seguimiento directo hasta el cierre."),
    ],
    deadline="<b>Muchas de estas decisiones tienen plazos de impugnación cortos.</b> Guarda las resoluciones y notificaciones con su fecha y escríbeme apenas las recibas.",
    faqs=[
      ("¿Qué es la declaración de salud incompatible?", "Es la facultad de la autoridad de declarar incompatible con el cargo la salud de un funcionario con licencias prolongadas. Se puede revisar y, en algunos casos, impugnar."),
      ("¿Atiendes a médicos de atención primaria municipal?", "Sí, a profesionales de la red pública: hospitales, servicios de salud y atención primaria."),
    ],
    blog=None,
  ),
  dict(
    slug="derecho-del-consumidor", icon="cart", name="Derecho del consumidor",
    card="Demandas por incumplimiento de contratos, cobros abusivos y defensa ante SERNAC.",
    title="Abogada derecho del consumidor | Demandas y SERNAC | Forza Legal",
    desc="Abogada en derecho del consumidor: demandas en Juzgado de Policía Local por cobros abusivos, productos defectuosos e incumplimientos; defensa de empresas ante SERNAC.",
    h1="Cuando una empresa no cumple, la ley del consumidor está de tu lado",
    intro="Productos defectuosos, servicios que no se prestaron, cobros que no corresponden. La Ley 19.496 te da herramientas concretas para exigir lo que pagaste.",
    situations=[
      "Una empresa no cumplió lo que prometió o se niega a hacer efectiva la garantía.",
      "Te hicieron cobros que no corresponden y no te los devuelven.",
      "Tu reclamo en SERNAC no se resolvió.",
      "Eres empresa y recibiste una demanda o un procedimiento del SERNAC.",
    ],
    how=[
      ("Evaluamos el caso", "Qué derecho se infringió y qué se puede pedir: devolución, indemnización y multa."),
      ("Intentamos una salida rápida", "Un requerimiento formal bien hecho resuelve muchos casos sin juicio."),
      ("Demandamos", "En el Juzgado de Policía Local que corresponda, o en acciones colectivas."),
      ("Defendemos empresas", "Respuesta a procedimientos del SERNAC y defensa en juicio."),
    ],
    deadline="<b>Las acciones del consumidor prescriben.</b> No esperes a que se acumulen meses: reúne boletas, contratos y correos y escríbeme.",
    faqs=[
      ("¿Necesito pasar por SERNAC antes de demandar?", "No es obligatorio. Puedes demandar directamente en el Juzgado de Policía Local."),
      ("¿Qué puedo pedir en la demanda?", "La reparación del daño, la devolución de lo pagado y que se sancione a la empresa con una multa."),
    ],
    blog=None,
  ),
  dict(
    slug="datos-personales", icon="lock", name="Protección de datos personales",
    card="Prepara a tu empresa o institución para la nueva Ley 21.719 de datos personales.",
    title="Asesoría en protección de datos personales | Ley 21.719 | Forza Legal",
    desc="Asesoría para empresas e instituciones en la nueva ley de datos personales (Ley 21.719): diagnóstico, políticas de privacidad, datos sensibles y capacitación de equipos.",
    h1="Prepara tu organización para la nueva ley de datos personales",
    intro="La Ley 21.719 cambia por completo cómo se deben tratar los datos personales en Chile y crea una agencia con facultad de fiscalizar y multar. Es mejor llegar preparado.",
    situations=[
      "Tu empresa recopila datos de clientes, trabajadores o pacientes y no tiene una política al día.",
      "Manejas datos sensibles (salud, biometría, menores).",
      "Necesitas revisar contratos con proveedores que acceden a tus datos.",
      "Quieres capacitar a tu equipo antes de que la ley sea exigible.",
    ],
    how=[
      ("Diagnóstico", "Qué datos tratas, para qué, dónde están y quién accede."),
      ("Documentos", "Política de privacidad, consentimientos, cláusulas con proveedores y protocolos ante filtraciones."),
      ("Datos sensibles", "Medidas reforzadas para información de salud y otros datos especialmente protegidos."),
      ("Capacitación", "Talleres prácticos para que el equipo sepa qué hacer en el día a día."),
    ],
    deadline="<b>Fecha clave.</b> La Ley 21.719 iba a entrar en vigencia el 1 de diciembre de 2026, pero su entrada en vigencia se aplazó a octubre de 2027. Es el tiempo justo para ordenarse sin apuro.",
    faqs=[
      ("¿La ley aplica a pymes?", "Sí. Aplica a toda organización que trate datos personales, aunque contempla un trato especial para empresas de menor tamaño."),
      ("¿Qué pasa si no cumplo?", "La ley clasifica las infracciones en leves, graves y gravísimas, con multas que aplicará la nueva Agencia de Protección de Datos Personales."),
    ],
    blog=None,
  ),
  dict(
    slug="capacitaciones", icon="users", name="Capacitaciones legales",
    card="Talleres para funcionarios públicos y empresas: probidad, sumarios, Ley Karin y datos personales.",
    title="Capacitaciones legales para instituciones y empresas | Forza Legal",
    desc="Talleres y capacitaciones dictados por una abogada y docente universitaria: sumarios administrativos, Ley Karin, probidad, contratación pública y protección de datos.",
    h1="Capacitaciones legales prácticas, dictadas por una docente universitaria",
    intro="Talleres pensados para equipos que necesitan aplicar la ley el lunes siguiente, no solo conocerla.",
    situations=[
      "Fiscales y actuarios que instruyen sumarios administrativos.",
      "Jefaturas que deben aplicar el protocolo de Ley Karin.",
      "Equipos de compras públicas y contratación.",
      "Empresas que se preparan para la ley de datos personales.",
    ],
    how=[
      ("Diagnóstico", "Conversamos sobre el equipo, el nivel y los problemas reales que enfrentan."),
      ("Diseño", "Contenido a medida, con casos y jurisprudencia reciente."),
      ("Taller", "Presencial u online, con ejercicios prácticos."),
      ("Material", "Guías y formatos que el equipo puede seguir usando."),
    ],
    deadline="<b>Formatos.</b> Charlas de 90 minutos, talleres de media jornada o programas de varias sesiones. Escríbeme y armamos una propuesta.",
    faqs=[
      ("¿Emites certificado de asistencia?", "Sí, se entrega constancia de participación a cada asistente."),
      ("¿Se puede contratar por Mercado Público?", "Sí, la contratación puede hacerse por los mecanismos de compra que use tu institución."),
    ],
    blog=None,
  ),
]

REASONS = [
  ("Atención directa", "Hablas conmigo, no con un intermediario. Sabes en qué está tu caso en cada etapa."),
  ("Estrategia clara", "Te explico tu situación jurídica en lenguaje simple y con opciones concretas."),
  ("Honorarios transparentes", "Todo queda por contrato. Pagas con débito, tarjeta en cuotas o transferencia."),
  ("Formación sólida", "Magíster en España y Chile, diplomados y actualización permanente."),
  ("Experiencia real", "Más de 10 años litigando, 8 de ellos dentro del sector público."),
]

STEPS = [
  ("Contacto", "Escríbeme por WhatsApp, Instagram o el formulario. Respondo en 24 horas hábiles."),
  ("Primera sesión", "Una hora, online o presencial, para analizar tu caso y su viabilidad."),
  ("Estrategia y honorarios", "Te entrego un plan de acción con honorarios fijados de antemano."),
  ("Inicio", "Firmamos el contrato y comienza la representación."),
  ("Seguimiento", "Te informo de cada avance, con comunicación directa."),
]

TESTIMONIALS = [
  ("Miguel", "Funcionario abogado", "Sumario administrativo"),
  ("Jaime", "Médico", "Sumario administrativo"),
  ("Catalina", "Emprendedora", "Derecho del consumidor"),
  ("Macarena", "Periodista", "Violencia intrafamiliar"),
  ("Agustina", "Funcionaria pública", "Salud incompatible"),
]

HOME_FAQS = [
  ("¿Cuánto cuesta la primera sesión?", "Tiene un valor fijo que te informo al agendar. En esa hora sales con un diagnóstico de tu caso y una propuesta de honorarios por escrito."),
  ("¿Atiendes fuera de Santiago?", "Sí. Las sesiones pueden ser online, así que atiendo casos de todo Chile."),
  ("¿Qué medios de pago aceptas?", "Débito, tarjeta de crédito en cuotas y transferencia."),
  ("¿Lo que te cuento es confidencial?", "Sí. Todo lo que me cuentes está protegido por el secreto profesional desde el primer mensaje."),
  ("¿En cuánto tiempo respondes?", "En un máximo de 24 horas hábiles."),
]

# Formato de artículo copiado de lo que funciona en blindamax.cl:
# título como pregunta + "Guía 2026", descripción que responde de entrada, subtítulos como preguntas,
# índice, preguntas frecuentes con datos estructurados, fuentes oficiales y "más artículos".
POSTS = [
  dict(
    slug="licencia-medica-rechazada-pasos-y-plazos",
    title="Me rechazaron la licencia médica: ¿qué hago? Pasos y plazos para reclamar",
    seo="Licencia médica rechazada: cómo reclamar ante COMPIN, Isapre y SUSESO (Guía 2026)",
    desc="Sí, puedes reclamar. Si eres de Isapre tienes 15 días hábiles para reclamar ante la COMPIN; si eres de Fonasa, primero pides reposición a la COMPIN y luego apelas a la SUSESO. Te explicamos cómo.",
    date="2026-12-17", date_txt="17 de diciembre de 2026", service="licencia-medica-rechazada", read="6 min",
    wa="Hola Gabriela, me rechazaron una licencia médica y quiero revisar mi caso.",
    sections=[
      ("motivo", "¿Por qué me rechazaron la licencia?", "<p>La resolución dice el motivo. Los más comunes son reposo injustificado, presentación fuera de plazo, incumplimiento del reposo y diagnóstico irrecuperable. Cada motivo pide antecedentes distintos, así que todo parte por leer bien esa resolución.</p>"),
      ("donde", "¿Dónde reclamo: COMPIN, Isapre o SUSESO?", "<ul><li><b>Si eres de Fonasa:</b> primero presentas un recurso de reposición ante la misma COMPIN. Si vuelve a rechazar, apelas ante la Superintendencia de Seguridad Social (SUSESO).</li><li><b>Si eres de Isapre:</b> si la Isapre rechazó o redujo tu licencia, tienes 15 días hábiles para reclamar ante la COMPIN, contados desde que recibiste la resolución. Después vienen la reposición ante la COMPIN y la apelación ante la SUSESO.</li></ul>"),
      ("documentos", "¿Qué documentos necesito?", "<p>El reclamo debe responder exactamente al motivo del rechazo. Normalmente vas a necesitar un informe actualizado de tu médico tratante, exámenes y, si el problema fue el plazo, el comprobante de entrega de la licencia al empleador.</p>"),
      ("como", "¿Cómo presento el reclamo?", "<p>La COMPIN y la SUSESO reciben reclamos en sus sitios web con ClaveÚnica. Guarda el comprobante y anota la fecha: desde ahí se cuentan los plazos siguientes.</p>"),
      ("sueldo", "¿Me devuelven lo que me descontaron?", "<p>Si la licencia se autoriza, se deja sin efecto el rechazo y nace el derecho al subsidio por incapacidad laboral. Ahí corresponde gestionar el pago de lo descontado.</p>"),
      ("abogado", "¿Cuándo conviene un abogado?", "<p>Si ya te rechazaron una reposición, si los montos son importantes o si eres funcionario público y el rechazo puede afectar tu carrera (por ejemplo, en una declaración de salud incompatible), una asesoría temprana evita perder plazos y argumentos.</p>"),
    ],
    faqs=[
      ("¿Cuánto tiempo tengo para reclamar una licencia rechazada por la Isapre?", "Tienes 15 días hábiles desde que recibiste la resolución para reclamar ante la COMPIN."),
      ("¿Puedo reclamar sin abogado?", "Sí. El trámite se hace en línea con ClaveÚnica. Un abogado ayuda cuando ya hubo un rechazo previo, los montos son altos o hay efectos en tu trabajo."),
      ("¿Qué pasa si la SUSESO me da la razón?", "La SUSESO instruye que se deje sin efecto el rechazo y se autorice la licencia, lo que da derecho al subsidio por incapacidad laboral."),
    ],
    sources=[
      ("ChileAtiende: reclamo contra una Isapre por licencia rechazada o reducida", "https://www.chileatiende.gob.cl/fichas/682-apelar-contra-una-isapre-el-rechazo-o-la-reduccion-de-una-licencia-medica"),
      ("SUSESO: cómo apelar una licencia rechazada por la COMPIN", "https://www.suseso.gob.cl/605/w3-article-738810.html"),
    ],
  ),
  dict(
    slug="culpa-grave-fraude-bancario",
    title="¿El banco dice que fue tu culpa? Qué es la culpa grave en un fraude bancario",
    seo="Fraude bancario y culpa grave: cuándo el banco debe devolverte el dinero (Guía 2026)",
    desc="No basta con que el banco lo diga: si cree que hubo culpa grave, debe probarlo ante un tribunal. Qué dice la Ley 20.009, los plazos para reclamar y qué han resuelto los tribunales en 2026.",
    date="2026-12-17", date_txt="17 de diciembre de 2026", service="fraude-bancario", read="5 min",
    wa="Hola Gabriela, sufrí un fraude bancario y el banco no me devuelve el dinero.",
    sections=[
      ("ley", "¿Qué dice la Ley 20.009?", "<p>La ley obliga al banco a cancelar los cargos o restituir los fondos de las operaciones que el cliente no reconoce, dentro de plazos breves. Si el banco cree que hubo dolo o culpa grave del cliente, no basta con negarse: debe llevar el caso a un tribunal y probarlo.</p>"),
      ("plazos", "¿Cuánto tiempo tengo para reclamar?", "<p>Desde que das aviso al banco tienes 30 días hábiles para reclamar las operaciones que no reconoces. Hoy el reclamo va con la denuncia y una declaración jurada, y el banco tiene 10 días hábiles para restituir hasta 35 UF (15 si fueron giros en cajero o avances), más 7 días hábiles para el monto que exceda.</p>"),
      ("culpa", "¿Qué es la culpa grave?", "<p>Es un descuido muy grosero, muy por encima de un error común. Durante 2026, la Corte de Apelaciones de Santiago y la Corte Suprema rechazaron varias demandas de bancos contra clientes víctimas de fraude porque el banco no logró acreditarla, por ejemplo cuando el cliente presionó un enlace que imitaba bien al banco.</p>"),
      ("hacer", "¿Qué hago si me pasó?", "<ul><li>Avisa al banco de inmediato y bloquea tus productos.</li><li>Haz la denuncia y guarda el comprobante.</li><li>Reclama por escrito las operaciones que no reconoces dentro del plazo.</li><li>Guarda mensajes, correos, capturas y el historial de llamadas.</li><li>Si el banco rechaza o no responde, busca asesoría antes de que venzan los plazos.</li></ul>"),
      ("demanda", "¿Y si el banco me demanda?", "<p>Recibir una demanda del banco en el Juzgado de Policía Local asusta, pero es justamente donde el banco debe probar lo que afirma. Una buena defensa revisa los resguardos de seguridad que el banco debió tener y no tuvo.</p>"),
    ],
    faqs=[
      ("¿El banco puede negarse a devolver el dinero de un fraude?", "Solo siguiendo el procedimiento de la Ley 20.009. Si alega dolo o culpa grave del cliente, debe probarlo ante un tribunal."),
      ("¿Hacer clic en un enlace falso es culpa grave?", "No necesariamente. Varios fallos de 2026 rechazaron demandas de bancos en casos de enlaces que imitaban bien al banco."),
      ("¿Dónde reclamo si el banco no responde?", "Además del reclamo al banco, se puede recurrir de protección o accionar ante el Juzgado de Policía Local, según el caso."),
    ],
    sources=[
      ("CMF Educa: Ley de Fraudes", "https://www.cmfchile.cl/educa/621/w3-article-29826.html"),
      ("SERNAC: plazos de restitución tras un fraude", "https://www.sernac.cl/604/w3-article-86521.html"),
      ("Diario Constitucional: Corte Suprema rechaza demanda de banco contra cliente víctima de transferencias fraudulentas (15-10-2026)", "https://www.diarioconstitucional.cl/2026/10/15/demanda-de-banco-contra-cliente-victima-de-transferencias-fraudulentas-se-rechaza-por-corte-suprema/"),
    ],
  ),
]

# Plan de artículos (calendario editorial), mezcla de guías permanentes y temas de actualidad, como el blog de BlindaMax.
BLOG_PLAN = [
  ("Guía", "¿Qué hacer en las primeras 24 horas después de un fraude bancario?"),
  ("Guía", "¿Me pueden descontar el sueldo si me rechazan la licencia médica?"),
  ("Guía", "Me notificaron un sumario administrativo: ¿qué hago en los primeros 5 días?"),
  ("Guía", "¿Cómo se presentan los descargos en un sumario? Estructura y errores comunes"),
  ("Guía", "Ley Karin en el sector público: ¿cómo funciona la denuncia y qué derechos tengo?"),
  ("Guía", "Licencia rechazada por reposo injustificado: qué antecedentes pedirle a tu médico"),
  ("Guía", "Phishing, SIM swap y llamadas falsas: cómo te roban y qué dice la ley"),
  ("Guía", "¿Qué es la declaración de salud incompatible y se puede impugnar?"),
  ("Guía", "Becas de especialidad: ¿qué pasa si no cumples el período asistencial?"),
  ("Guía", "Ley 21.719 de datos personales: checklist para pymes antes de octubre de 2027"),
  ("Actualidad", "Comentario de fallo: Corte Suprema y culpa grave del cliente (cada fallo relevante)"),
  ("Actualidad", "Cifras de reclamos por fraude en la CMF: qué bancos y qué montos"),
  ("Actualidad", "Temporada de licencias de invierno: por qué aumentan los rechazos"),
  ("Actualidad", "Estafas de fin de año y Black Friday: cómo protegerte y qué reclamar"),
  ("Actualidad", "Cambios en la Ley de Fraudes: qué cambió para el cliente"),
  ("Actualidad", "Dictámenes de Contraloría del mes sobre sumarios y funcionarios"),
]

POSTS += [
  dict(
    slug="que-hacer-primeras-24-horas-fraude-bancario",
    title="¿Qué hacer en las primeras 24 horas después de un fraude bancario?",
    seo="Me hicieron un fraude bancario: qué hacer en las primeras 24 horas (Guía 2026)",
    desc="Avisa al banco y bloquea tus productos, haz la denuncia, reclama por escrito y guarda todo. Si no envías la denuncia al banco dentro de 30 días corridos desde el aviso, se entiende que te retractaste.",
    date="2026-12-17", date_txt="17 de diciembre de 2026", service="fraude-bancario", read="5 min",
    wa="Hola Gabriela, acabo de sufrir un fraude bancario y necesito orientación.",
    sections=[
      ("aviso", "¿Qué hago apenas me doy cuenta?", "<p>Llama al banco o entra a su aplicación y pide el bloqueo de tus tarjetas y productos. El banco debe darte un número o código de seguimiento con la fecha y hora del aviso, y bloquear el medio de pago de inmediato. Anota ese código: es la prueba de cuándo avisaste.</p>"),
      ("denuncia", "¿Dónde hago la denuncia?", "<p>Puedes denunciar en la PDI, en Carabineros, en el Ministerio Público (también en línea con ClaveÚnica) o en cualquier tribunal con competencia penal. Guarda el comprobante, porque el banco lo va a pedir.</p>"),
      ("reclamo", "¿Cómo reclamo las operaciones que no hice?", "<p>Ingresa el reclamo al banco por escrito, indicando cada operación que no reconoces. El banco puede pedirte una declaración jurada simple con el monto, la fecha, el producto y el medio por el que ocurrió el fraude. Presentarla no te pone en riesgo: es la vía para recuperar tu dinero.</p>"),
      ("plazos", "¿Qué plazos tengo?", "<ul><li><b>30 días hábiles</b> desde el aviso para reclamar las operaciones que no reconoces.</li><li><b>30 días corridos</b> desde el aviso para enviar al banco el respaldo de la denuncia. Si no lo envías, se entiende que te retractaste y no habrá devolución.</li><li>El banco tiene <b>10 días hábiles</b> para devolver hasta 35 UF (15 si fueron giros en cajero o avances en efectivo) y 7 días hábiles adicionales para el monto que exceda.</li></ul>"),
      ("pruebas", "¿Qué pruebas debo guardar?", "<p>Capturas de los mensajes o correos falsos, el registro de llamadas, los comprobantes de aviso, denuncia y reclamo, y las cartolas con las operaciones. Todo eso sirve si el banco rechaza el reclamo o te demanda.</p>"),
      ("rechazo", "¿Y si el banco rechaza mi reclamo?", "<p>Si el banco cree que hubo dolo o culpa grave tuya, debe probarlo ante un tribunal. No basta con una carta de rechazo. En ese escenario conviene asesorarse antes de que venzan los plazos.</p>"),
    ],
    faqs=[
      ("¿Sirve si aviso al banco por la app?", "Sí, siempre que quede registro. Pide o guarda el código de seguimiento con la fecha y hora del aviso."),
      ("¿Qué pasa si no hago la denuncia?", "Sin el respaldo de la denuncia enviado al banco dentro de 30 días corridos desde el aviso, se entiende que te retractaste y el banco no restituye."),
      ("¿El banco me puede pedir una declaración jurada?", "Sí. Puede exigir una declaración jurada simple con el monto, la fecha, el producto y el medio del fraude, y debe darte canales para presentarla."),
    ],
    sources=[
      ("SERNAC: ¿Qué hacer ante un fraude?", "https://www.sernac.cl/portal/604/w3-propertyvalue-67674.html"),
      ("CMF Educa: Ley de Fraudes", "https://www.cmfchile.cl/educa/621/w3-article-29826.html"),
      ("Ley 20.009 en LeyChile (BCN)", "https://www.bcn.cl/leychile/navegar?idLey=20009"),
    ],
  ),
  dict(
    slug="descuento-sueldo-licencia-medica-rechazada",
    title="¿Me pueden descontar el sueldo si me rechazan la licencia médica?",
    seo="Licencia rechazada y descuento de sueldo: cuándo procede y cómo evitarlo (Guía 2026)",
    desc="Sí, si el rechazo queda a firme el empleador puede descontar los días no trabajados. Por eso es clave reclamar dentro de plazo: mientras el reclamo está en curso, el rechazo no está a firme.",
    date="2026-12-17", date_txt="17 de diciembre de 2026", service="licencia-medica-rechazada", read="4 min",
    wa="Hola Gabriela, me rechazaron una licencia y me van a descontar el sueldo.",
    sections=[
      ("regla", "¿Por qué pueden descontarme?", "<p>Cuando la licencia se rechaza, los días de ausencia quedan sin justificación legal y no nace el derecho al subsidio. Por eso la Dirección del Trabajo ha dicho que corresponde devolver o descontar lo pagado por esos días.</p>"),
      ("cuando", "¿Desde cuándo pueden descontar?", "<p>La Dirección del Trabajo ha señalado que el descuento o reintegro procede una vez que está a firme la resolución que rechazó o redujo la licencia. En la práctica, eso ocurre cuando se resolvieron los reclamos o cuando venció el plazo para reclamar sin hacerlo.</p>"),
      ("cuotas", "¿Me pueden descontar todo de una vez?", "<p>La Dirección del Trabajo ha dicho que este descuento es obligatorio y sin tope. Igual conviene conversar con tu empleador y revisar tu caso: muchas veces el problema real es que el reclamo no se presentó o se presentó mal.</p>"),
      ("evitar", "¿Cómo evito el descuento?", "<ul><li>Lee el motivo del rechazo apenas te notifiquen.</li><li>Reclama dentro de plazo: si eres de Isapre, 15 días hábiles ante la COMPIN; si eres de Fonasa, reposición ante la COMPIN y luego apelación a la SUSESO.</li><li>Acompaña antecedentes que respondan al motivo exacto del rechazo.</li><li>Avisa por escrito a tu empleador que reclamaste.</li></ul>"),
      ("aprobada", "¿Y si después me aprueban la licencia?", "<p>Si la licencia se autoriza, nace el derecho al subsidio por incapacidad laboral y corresponde gestionar el pago de lo que se descontó.</p>"),
    ],
    faqs=[
      ("¿Me pueden descontar mientras reclamo?", "Por regla general, el descuento procede cuando el rechazo queda a firme. Hay casos especiales según el tipo de empleador, por eso conviene revisar el tuyo."),
      ("¿El descuento tiene tope?", "La Dirección del Trabajo ha dicho que es obligatorio y sin tope."),
      ("Soy funcionario público, ¿aplica lo mismo?", "Hay reglas propias y también efectos en la carrera, como la salud incompatible. Revisa tu caso antes de que venzan los plazos."),
    ],
    sources=[
      ("Dirección del Trabajo: Ord. 4007 (2018), licencia rechazada y descuento", "https://www.dt.gob.cl/legislacion/1611/w3-article-115705.html"),
      ("Dirección del Trabajo: descuento una vez a firme la resolución", "https://dt.gob.cl/legislacion/1624/w3-article-128924.html"),
      ("ChileAtiende: reclamo contra una Isapre por licencia rechazada", "https://www.chileatiende.gob.cl/fichas/682-apelar-contra-una-isapre-el-rechazo-o-la-reduccion-de-una-licencia-medica"),
    ],
  ),
  dict(
    slug="me-notificaron-un-sumario-administrativo",
    title="Me notificaron un sumario administrativo: ¿qué hago en los primeros días?",
    seo="Sumario administrativo: qué hacer al ser notificado, cargos y plazo de descargos (Guía 2026)",
    desc="No declares sin asesoría y anota cada fecha. El sumario es secreto hasta la formulación de cargos; desde que te notifican los cargos tienes 5 días hábiles para presentar descargos, prorrogables por 5 más.",
    date="2026-12-17", date_txt="17 de diciembre de 2026", service="sumario-administrativo", read="6 min",
    wa="Hola Gabriela, me notificaron un sumario administrativo y necesito asesoría.",
    sections=[
      ("que-es", "¿Qué es un sumario administrativo?", "<p>Es el procedimiento con que la administración investiga si un funcionario cometió una falta y, si corresponde, aplica una medida disciplinaria. Lo conduce un fiscal designado por la autoridad.</p>"),
      ("etapas", "¿Cuáles son sus etapas?", "<p>Primero viene la investigación, que es secreta. Luego, si el fiscal encuentra mérito, formula cargos: desde ese momento el sumario deja de ser secreto para ti y para tu abogado. Después vienen los descargos, la prueba, la vista fiscal y la resolución de la autoridad.</p>"),
      ("descargos", "¿Cuánto plazo tengo para los descargos?", "<p>Desde que te notifican los cargos tienes <b>5 días hábiles</b> para presentar descargos, defensas y pedir o presentar pruebas. Ese plazo se puede prorrogar por 5 días más si lo pides antes de que venza. En una investigación sumaria, en cambio, el plazo es de 2 días hábiles.</p>"),
      ("primeros", "¿Qué hago en los primeros días?", "<ul><li>Anota la fecha exacta de cada notificación.</li><li>Pide copia de lo que te notifiquen y guárdala.</li><li>No declares ni firmes nada sin entender sus efectos.</li><li>Reúne correos, documentos y nombres de posibles testigos.</li><li>Busca asesoría antes de la formulación de cargos, no después.</li></ul>"),
      ("cargos", "¿Qué deben decir los cargos?", "<p>Los cargos deben referirse a hechos precisos y concretos. Una formulación genérica impide defenderse, y ese es uno de los puntos que se revisan en una buena defensa.</p>"),
      ("despues", "¿Qué pasa si me sancionan?", "<p>Existen recursos administrativos contra la medida y la posibilidad de reclamar ante la Contraloría por vicios de legalidad. Si corresponde, también hay acciones judiciales.</p>"),
    ],
    faqs=[
      ("¿Puedo tener abogado en un sumario?", "Sí. Tienes derecho a defensa y conviene contar con ella desde el inicio."),
      ("¿El sumario es secreto?", "Sí, hasta la formulación de cargos. Desde ese momento deja de serlo para el inculpado y su abogado."),
      ("¿Qué pasa si no presento descargos?", "El procedimiento sigue y el fiscal resuelve con lo que tiene. Es la principal oportunidad para defenderte."),
    ],
    sources=[
      ("SUSESO: texto del artículo 138 del Estatuto Administrativo (DFL 29)", "https://www.suseso.gob.cl/612/w3-propertyvalue-177351.html"),
      ("Colegio de Profesores: guía sobre sumario administrativo", "https://colegiodeprofesores.cl/wp-content/uploads/2024/07/Sumario_Administrativo_jul2024.pdf"),
    ],
  ),
  dict(
    slug="ley-karin-sector-publico",
    title="Ley Karin en el sector público: ¿cómo funciona la denuncia y qué derechos tengo?",
    seo="Ley Karin para funcionarios públicos: denuncia, investigación y derechos (Guía 2026)",
    desc="La Ley Karin rige desde el 1 de agosto de 2024. En el sector público, una denuncia por acoso laboral, sexual o violencia en el trabajo se investiga mediante investigación sumaria o sumario administrativo, con medidas de resguardo.",
    date="2026-12-17", date_txt="17 de diciembre de 2026", service="sumario-administrativo", read="5 min",
    wa="Hola Gabriela, quiero consultar por un caso de Ley Karin en el sector público.",
    sections=[
      ("que-es", "¿Qué es la Ley Karin?", "<p>Es la Ley 21.643, publicada el 15 de enero de 2024 y vigente desde el 1 de agosto de 2024. Regula la prevención, investigación y sanción del acoso laboral, el acoso sexual y la violencia en el trabajo, tanto en empresas como en el Estado.</p>"),
      ("cambio", "¿Qué cambió en el acoso laboral?", "<p>Antes se exigía que la conducta fuera reiterada. Con la Ley Karin, ya no se requiere reiteración: una sola conducta puede constituir acoso laboral.</p>"),
      ("publico", "¿Cómo se investiga en el sector público?", "<p>En el Estado, la denuncia se investiga mediante una investigación sumaria o un sumario administrativo, según la gravedad de los hechos. Durante la investigación deben adoptarse medidas de resguardo para proteger a la persona denunciante.</p>"),
      ("denunciante", "Si denuncio, ¿qué derechos tengo?", "<ul><li>A que la denuncia se investigue con debido proceso y confidencialidad.</li><li>A medidas de resguardo durante la investigación.</li><li>A que se respete tu intimidad y tus datos personales.</li></ul>"),
      ("denunciado", "Si me denunciaron, ¿qué derechos tengo?", "<p>Los mismos de cualquier procedimiento disciplinario: conocer los cargos, presentar descargos y prueba, y recurrir de la medida que se aplique. La Ley Karin no creó delitos: el acoso laboral o sexual son infracciones, no delitos penales en sí.</p>"),
    ],
    faqs=[
      ("¿Desde cuándo rige la Ley Karin?", "Desde el 1 de agosto de 2024."),
      ("¿Se necesita que el acoso sea reiterado?", "No. Con la Ley Karin, una sola conducta puede constituir acoso laboral."),
      ("¿Quién investiga en un servicio público?", "El propio servicio, mediante investigación sumaria o sumario administrativo, según la gravedad."),
    ],
    sources=[
      ("Ley 21.643 en LeyChile (BCN)", "https://www.bcn.cl/leychile/navegar?i=1200096"),
      ("Contraloría / Servicio Civil: Ley Karin en el sector público (webinar)", "https://www.serviciocivil.cl/wp-content/uploads/2024/06/CGR-130624-Webinar-Ley-Karin.pdf"),
    ],
  ),
  dict(
    slug="salud-incompatible-funcionarios-publicos",
    title="¿Qué es la declaración de salud incompatible y se puede impugnar?",
    seo="Salud incompatible: cuándo te pueden declarar vacante el cargo por licencias (Guía 2026)",
    desc="La autoridad puede declarar la salud incompatible si el funcionario usó más de seis meses de licencia en los últimos dos años, sin declaración de salud irrecuperable. No todas las licencias cuentan: las rechazadas y las de accidente del trabajo quedan fuera.",
    date="2026-12-17", date_txt="17 de diciembre de 2026", service="funcionarios-de-la-salud", read="5 min",
    wa="Hola Gabriela, me quieren declarar salud incompatible y necesito asesoría.",
    sections=[
      ("que-es", "¿Qué dice el artículo 151?", "<p>El artículo 151 del Estatuto Administrativo permite al jefe superior del servicio considerar como salud incompatible con el cargo haber usado licencia médica por más de seis meses, continuos o discontinuos, en los últimos dos años, sin que exista declaración de salud irrecuperable. Si se declara, el cargo queda vacante.</p>"),
      ("cuentan", "¿Qué licencias no cuentan?", "<ul><li>Las licencias por accidente del trabajo o enfermedad profesional.</li><li>Las licencias rechazadas: según la SUSESO, no se consideran para el cómputo de los seis meses.</li></ul><p>Revisar el cómputo día por día es el primer paso de cualquier defensa.</p>"),
      ("tribunales", "¿Qué han dicho los tribunales?", "<p>La Corte Suprema ha validado en 2026 declaraciones de vacancia aunque la COMPIN haya dicho que la salud del funcionario es recuperable, porque considera que la causal opera de forma objetiva. Al mismo tiempo, en 2026 se presentaron requerimientos ante el Tribunal Constitucional que cuestionan esa aplicación automática. Es un tema en discusión.</p>"),
      ("hacer", "¿Qué puedo hacer?", "<ul><li>Revisar si el cómputo de licencias es correcto.</li><li>Verificar si hay licencias que no debían contarse.</li><li>Revisar si la resolución está debidamente fundada.</li><li>Evaluar los recursos administrativos y judiciales dentro de plazo.</li></ul>"),
    ],
    faqs=[
      ("¿Cuántos días de licencia gatillan la causal?", "Más de seis meses, continuos o discontinuos, dentro de los últimos dos años."),
      ("¿Cuentan las licencias rechazadas?", "No. Según la SUSESO, una licencia rechazada no se considera para el cómputo."),
      ("Si la COMPIN dice que mi salud es recuperable, ¿me protege?", "No necesariamente. La Corte Suprema ha validado vacancias en ese escenario, aunque el tema está en discusión ante el Tribunal Constitucional."),
    ],
    sources=[
      ("SUSESO: texto del artículo 151 del Estatuto Administrativo", "https://www.suseso.gob.cl/612/w3-propertyvalue-177394.html"),
      ("SUSESO: licencias rechazadas no cuentan para el artículo 151", "https://www.suseso.gob.cl/612/w3-article-734868.html"),
      ("Diario Constitucional: Corte Suprema valida vacancia por salud incompatible (sept. 2026)", "https://www.diarioconstitucional.cl/2026/09/30/corte-suprema-valida-desvinculacion-de-funcionaria-que-acumulo-mas-de-180-dias-de-licencia-pese-a-informe-favorable-de-la-compin/"),
    ],
  ),
  dict(
    slug="ley-datos-personales-checklist-pymes",
    title="Ley de datos personales: checklist para pymes antes de octubre de 2027",
    seo="Ley 21.719 de datos personales: qué debe hacer tu pyme antes del 15 de octubre de 2027",
    desc="La nueva ley de datos personales (Ley 21.719) entra en vigencia el 15 de octubre de 2027, tras la postergación de la Ley 21.855. Las obligaciones no cambiaron: estos son los pasos para llegar preparado.",
    date="2026-12-17", date_txt="17 de diciembre de 2026", service="datos-personales", read="5 min",
    wa="Hola Gabriela, quiero preparar mi empresa para la nueva ley de datos personales.",
    sections=[
      ("fecha", "¿Cuándo entra en vigencia?", "<p>La Ley 21.719 iba a regir el 1 de diciembre de 2026. La Ley 21.855, publicada el 23 de noviembre de 2026, la postergó al <b>15 de octubre de 2027</b>. Solo cambió la fecha: las obligaciones de quienes tratan datos siguen igual.</p>"),
      ("multas", "¿Qué arriesga una empresa?", "<p>La ley crea la Agencia de Protección de Datos Personales y clasifica las infracciones en leves, graves y gravísimas. Las multas pueden llegar a 20.000 UTM por infracciones gravísimas y, si hay reincidencia, al 4% de los ingresos anuales. Durante el primer año, las pymes reciben amonestaciones por escrito en vez de multas.</p>"),
      ("checklist", "Checklist para tu pyme", "<ol><li><b>Inventario:</b> qué datos tienes de clientes, trabajadores y proveedores, y dónde están.</li><li><b>Para qué:</b> anota la finalidad de cada uso y bórralo si no la tiene.</li><li><b>Consentimiento:</b> revisa formularios, contratos y bases de datos de marketing.</li><li><b>Datos sensibles:</b> salud, biometría y datos de menores necesitan resguardo reforzado.</li><li><b>Proveedores:</b> revisa los contratos con quienes acceden a tus datos.</li><li><b>Seguridad:</b> accesos, contraseñas y qué hacer si hay una filtración.</li><li><b>Derechos:</b> define cómo vas a responder si alguien pide acceder, corregir o eliminar sus datos.</li><li><b>Capacitación:</b> tu equipo debe saber qué puede y qué no puede hacer.</li></ol>"),
      ("ahora", "¿Por qué empezar ahora?", "<p>Ordenar las bases de datos y los contratos toma meses. Partir con tiempo permite hacerlo sin apuro y sin paralizar la operación.</p>"),
    ],
    faqs=[
      ("¿La ley aplica a pymes?", "Sí. Aplica a toda organización que trate datos personales, con un trato especial el primer año para las empresas de menor tamaño."),
      ("¿Cambió algo además de la fecha?", "La Ley 21.855 cambió la fecha y la composición del consejo de la Agencia, pero no las obligaciones de quienes tratan datos."),
    ],
    sources=[
      ("Diario Constitucional: ley que posterga la Ley 21.719 al 15 de octubre de 2027", "https://www.diarioconstitucional.cl/estudios-juridicos/se-publica-ley-que-posterga-la-entrada-en-vigencia-de-la-ley-de-proteccion-de-datos-personales-al-15"),
      ("Garrigues: qué cambia con la Ley 21.855", "https://www.garrigues.com/node/16427"),
      ("BCN: Balance legislativo de la Ley 21.719", "https://www.bcn.cl/balance-legislativo/detalle/ficha_LEY_21719_2024-12-13"),
    ],
  ),
]

BLOG_PLAN = [
  ("Guía", "¿Cómo se presentan los descargos en un sumario? Estructura y errores comunes"),
  ("Guía", "Licencia rechazada por reposo injustificado: qué antecedentes pedirle a tu médico"),
  ("Guía", "Phishing, SIM swap y llamadas falsas: cómo te roban y qué dice la ley"),
  ("Guía", "Becas de especialidad: ¿qué pasa si no cumples el período asistencial?"),
  ("Actualidad", "Comentario de fallo: Corte Suprema y culpa grave del cliente (cada fallo relevante)"),
  ("Actualidad", "Cifras de reclamos por fraude en la CMF: qué bancos y qué montos"),
  ("Actualidad", "Temporada de licencias de invierno: por qué aumentan los rechazos"),
  ("Actualidad", "Estafas de fin de año y Black Friday: cómo protegerte y qué reclamar"),
  ("Actualidad", "Dictámenes de Contraloría del mes sobre sumarios y funcionarios"),
]
