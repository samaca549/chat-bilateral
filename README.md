Implementación de Chat Bidireccional con Sockets y Hilos en Python
Este documento describe la arquitectura y lógica de un sistema de chat cliente-servidor desarrollado en Python. El sistema utiliza Sockets TCP para la transmisión de datos y la librería threading para la gestión de procesos concurrentes, permitiendo que ambos extremos envíen y reciban mensajes simultáneamente sin bloquear la ejecución.

1. Inicialización del Sistema
El proyecto consta de dos terminales ejecutándose independientemente. A continuación se muestra el estado inicial de cada componente al arrancar el programa.

Estado del Servidor al iniciar: El servidor se pone en marcha, crea el socket y queda a la espera de conexiones entrantes.

Estado del Cliente al iniciar: El cliente inicia su ejecución preparándose para solicitar la conexión al puerto designado.

Establecimiento de Conexión: Una vez el cliente solicita el acceso, el servidor acepta la conexión y se establece el canal de comunicación.

2. Arquitectura y Lógica Operativa
El sistema opera bajo un esquema Full-Duplex simulado mediante hilos. El uso del protocolo TCP garantiza una conexión estable y confiable, fundamental para el intercambio continuo de mensajes.

Funcionamiento del Servidor
Es el punto inicial de la comunicación. Sus pasos clave son:

Bind y Listen: Vincula el socket a localhost y un puerto fijo, escuchando peticiones.

Aceptación: Al conectarse un usuario, acepta la conexión e inicia un hilo secundario dedicado exclusivamente a recibir mensajes.

Hilo Principal: El servidor mantiene el hilo principal libre para que el administrador pueda escribir y enviar mensajes en cualquier momento.

Funcionamiento del Cliente
Opera simétricamente al servidor una vez conectado:

Conexión: Se conecta a la dirección IP y puerto del servidor.

Recepción: Inicia su propio hilo independiente para escuchar lo que envía el servidor.

Envío: Permite al usuario escribir desde el hilo principal.

3. Comunicación Bidireccional y Concurrencia
El aspecto técnico más relevante de esta implementación es el uso de hilos (threads). Sin ellos, el chat sería secuencial (bloqueante): un usuario tendría que esperar a recibir una respuesta para poder escribir otra vez.

Beneficios de la implementación con hilos:

No bloqueante: La recepción de mensajes ocurre en segundo plano.

Fluidez: Ambos usuarios pueden escribir múltiples veces sin esperar turno.

Simetría: Tanto cliente como servidor tienen capacidad de envío y escucha simultánea.

Demostración del intercambio de mensajes: En las siguientes imágenes se aprecia cómo el flujo de mensajes es continuo y se gestiona la desconexión o el intercambio de datos en tiempo real.
