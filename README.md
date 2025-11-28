Implementación de Chat Bidireccional con Sockets  en Python
Este documento describe la  lógica de un sistema de chat cliente-servidor desarrollado en Python. El sistema utiliza Sockets para la transmisión de datos y la librería threading para la gestión de procesos , permitiendo que ambos extremos envíen y reciban mensajes simultáneamente sin bloquear la ejecución.

1. Inicialización del Sistema
El proyecto consta de dos terminales ejecutándose independientemente. A continuación se muestra el estado inicial de cada componente al arrancar el programa.
servidor
Estado del Servidor al iniciar: El servidor se pone en marcha, crea el socket y queda a la espera de conexiones entrantes.
<img width="1406" height="190" alt="{BE14FD08-10DC-4C2C-858D-4A98C169140C}" src="https://github.com/user-attachments/assets/a01c2fc5-0fa3-45cf-8482-9f12362280f3" />
Estado del Cliente al iniciar: El cliente inicia su ejecución preparándose para solicitar la conexión al puerto designado.
<img width="1638" height="136" alt="{5F526E38-42D9-42A3-B499-9A181E5B680B}" src="https://github.com/user-attachments/assets/e7689a26-47d3-49b7-a94a-5b05b9d229c0" />
Establecimiento de Conexión: Una vez el cliente solicita el acceso, el servidor acepta la conexión y se establece el canal de comunicación.
<img width="1407" height="250" alt="{B119F7AC-F3D7-4067-9C2A-86F99D974593}" src="https://github.com/user-attachments/assets/a7fa0ce7-4716-49c5-b807-2ff7d7fbf984" />

2. Arquitectura y Lógica Operativa
El uso del protocolo TCP garantiza una conexión estable y confiable, fundamental para el intercambio continuo de mensajes.
<img width="1846" height="443" alt="{38F15EF6-B0CA-4B7A-97C0-EAAA4EE47007}" src="https://github.com/user-attachments/assets/19dc6286-9484-48d9-8b8d-719e2ede53b9" />
<img width="1857" height="317" alt="{72FC4CAC-3318-4C7B-8CB2-0ADBE99EC8F5}" src="https://github.com/user-attachments/assets/6125c85f-32d2-43d2-b9a8-e5278f192fbe" />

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
<img width="1920" height="455" alt="{7A46FBF1-338D-449B-B426-1A6E0CD9E998}" src="https://github.com/user-attachments/assets/ea8a2a7f-0d8e-423d-a75f-c93123043ed3" />

<img width="1877" height="329" alt="{D766F1A6-43B5-495C-BA9C-B58B05FE2C16}" src="https://github.com/user-attachments/assets/77db3741-86ed-493a-831a-503975293497" />

 La recepción de mensajes ocurre en segundo plano.

Fluidez: Ambos usuarios pueden escribir múltiples veces sin esperar turno.

Simetría: Tanto cliente como servidor tienen capacidad de envío y escucha simultánea.

Demostración del intercambio de mensajes: En las siguientes imágenes se aprecia cómo el flujo de mensajes es continuo y se gestiona la desconexión o el intercambio de datos en tiempo real.
