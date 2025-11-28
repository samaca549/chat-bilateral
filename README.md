Implementación de un Chat Bidireccional con Sockets en Python

Este documento tiene como propósito explicar el funcionamiento y la lógica general del programa desarrollado para implementar un chat bidireccional entre un servidor y un cliente utilizando sockets TCP y programación concurrente con hilos en Python. El objetivo principal es permitir que tanto el servidor como el cliente puedan enviar y recibir mensajes simultáneamente sin bloquear la ejecución.
<img width="384" height="97" alt="{9D063A52-A3EB-49AE-8961-1B1BAED589F9}" src="https://github.com/user-attachments/assets/60e0e790-6c2a-4c45-a645-9729e13d970d" />
<img width="352" height="82" alt="{D1699676-CEA5-4276-858D-D0E9194F752C}" src="https://github.com/user-attachments/assets/18584f39-c1b4-48f1-859d-ebf8e1302450" />
<img width="376" height="189" alt="{440A5628-31ED-41DB-94B7-1D6A40CC9F3A}" src="https://github.com/user-attachments/assets/bfd7655e-05f3-411a-a7d0-8832f8256592" />

1. Descripción general del sistema

El proyecto está dividido en dos programas independientes: un servidor y un cliente. Ambos se ejecutan en terminales distintas y establecen una comunicación mediante un socket TCP. El uso de TCP garantiza una conexión estable y confiable, lo cual es fundamental para el intercambio continuo de mensajes.

Además, tanto el servidor como el cliente utilizan hilos (threads). Esto es esencial porque permite que cada programa pueda escuchar mensajes entrantes mientras el usuario escribe mensajes de salida. Sin hilos, la aplicación quedaría esperando a que lleguen datos, bloqueando la posibilidad de escribir, o viceversa.

2. Funcionamiento del servidor

El servidor es el punto inicial de la comunicación. Su funcionamiento se puede resumir en los siguientes pasos:

Crea un socket TCP específico para conexiones de tipo flujo.
<img width="721" height="885" alt="{0EB4236A-849C-459A-88BD-1BD57C138663}" src="https://github.com/user-attachments/assets/d83f608c-4bf3-43d0-b1f7-216ac852c753" />


Lo vincula a una dirección y a un puerto local, en este caso localhost y un puerto fijo.

Comienza a escuchar conexiones entrantes.

Cuando un cliente se conecta, el servidor acepta la conexión y establece un canal de comunicación.

Para poder recibir mensajes sin detener el flujo de ejecución, inicia un hilo dedicado exclusivamente a la recepción de datos provenientes del cliente.

En el hilo principal, el servidor se queda leyendo los mensajes que el usuario del servidor escribe y enviándolos al cliente.

Cuando cualquiera de los dos envía el comando “salir”, la conexión se cierra de manera controlada.

De este modo, el servidor puede recibir mensajes en segundo plano mientras el usuario del servidor continúa escribiendo.

3. Funcionamiento del cliente

El cliente comparte la misma lógica operativa que el servidor, con la diferencia de que no escucha conexiones, sino que se conecta al servidor ya iniciado.

Su funcionamiento se resume así:

Crea un socket TCP.

Se conecta al servidor utilizando la dirección y el puerto configurados.

Muestra un mensaje indicando que la conexión fue exitosa.

Inicia un hilo independiente para recibir mensajes enviados desde el servidor.

En el hilo principal, el usuario del cliente escribe mensajes que se envían al servidor.

Al igual que en el servidor, el cliente puede cerrar la comunicación escribiendo el comando “salir”.

El cliente y el servidor funcionan simétricamente: ambos tienen un hilo de recepción y un hilo principal dedicado al envío.
<img width="705" height="863" alt="{FAE74E19-16D8-4FBF-A0E8-4B6823E66034}" src="https://github.com/user-attachments/assets/05c04ad6-6c75-4a62-9f13-95ee6d564b74" />

4. Comunicación bidireccional

El uso de hilos permite que cada lado del chat pueda enviar y recibir mensajes al mismo tiempo. Sin esta estructura, la comunicación quedaría limitada a un esquema rígido donde un extremo debería esperar a que el otro termine de escribir o enviar datos, lo cual no es práctico para un chat.

Con los hilos se logra:

Recepción continua de mensajes sin bloquear la ejecución.
<img width="960" height="341" alt="{A0D50899-4386-4588-AE55-692E78F58E99}" src="https://github.com/user-attachments/assets/ff0b1992-33e8-4abc-8547-1242eb5fc61b" />
<img width="625" height="232" alt="{F355F462-4F3C-4A96-A652-24DE5C0D876C}" src="https://github.com/user-attachments/assets/3718f598-b33c-4d26-bf35-44d682a734c1" />

Escritura libre en cualquier momento por parte del usuario.

Fluidez en el intercambio de mensajes.

Simulación similar a un chat real.
