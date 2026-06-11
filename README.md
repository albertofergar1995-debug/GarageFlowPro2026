GarageFlow PRO es una solución digital e integral de nivel empresarial diseñada para la automatización,
gestión avanzada y optimización operativa de talleres mecánicos modernos.
El sistema combina el procesamiento de hardware en tiempo real con interfaces web dinámicas de alta fidelidad,
asegurando un control absoluto sobre el flujo de los vehículos y una comunicación transparente con el cliente.

Recepción ANPR Inteligente: Automatización del ingreso al taller mediante lectura de flujo continuo de vídeo y persistencia inmediata en la base de datos cloud.

Control de Tiempos y Alertas de Retraso: Algoritmo en frontend que calcula de forma analítica el tiempo de estancia restando la hora actual menos el marcador created_at (timestamptz). Dispara alertas visuales en rojo si los vehículos en estados operativos (Recibido, Revisado, En proceso o Petición de repuesto) superan el umbral configurado de 24 horas.

Notificaciones de WhatsApp Proactivas: Integración de la API de comunicación que recupera y desencripta localmente en el navegador el teléfono del cliente mediante criptografía CryptoJS (AES-256), cargando plantillas de texto dinámicas adaptadas al estado de la avería.

Filtros Operativos de Cuadro de Mandos: Inclusión del nuevo "Filtro: Marcha/Parada" para auditar y segmentar la productividad y los cuellos de botella en los boxes de reparación.

Sistema Multilingüe Premium: Selector dinámico internacional en cabecera mediante banderas de alta resolución (Español, Inglés con iconografía oficial del Reino Unido y Francés) con persistencia de sesión a través de localStorage.

Persistencia Segura en la Nube: Integración nativa con el SDK de Supabase, aplicando políticas de Seguridad a Nivel de Fila (RLS) en almacenamiento multimedia y persistencia relacional.
