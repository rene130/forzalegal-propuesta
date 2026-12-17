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
