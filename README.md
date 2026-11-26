# Sistema de supervisión del captador electrostático de niebla

## Introducción

El Centro Científico Tecnológico de Valparaíso (CCTVal) junto al startup Reko Water están desarrollando un captador de niebla activo que supera la eficiencia de los sistemas tradicionales y promete convertir la camanchaca en una fuente de agua inagotable.

El sistema utiliza un campo eléctrico que favorece la atracción de las microgotas presentes en la niebla hacia una malla colectora, donde se acumulan y forman gotas de mayor tamaño que caen por gravedad hacia un estanque de almacenamiento.

Esto se logra con alto voltaje, por lo que es esencial un monitoreo continuo a distancia del sistema.

## Estructura

En este repositorio hay varias cosas mezcladas, a saber:

1. El código a ser ejecutado por el arduino que tiene los sensores y que se conecta por conexión serial a la Raspberry
1. El código a ser ejecutado por la Raspberry, que recibe comandos y envía datos a través de la nube de Google
1. El código a ser ejecutado por el usuario, que envía comandos y recibe datos desde la nube.

## Contacto

Este código ha sido desarrollado en el [CCTVal](cctval.cl) por Mauricio Aros y Vicente Saona. Dudas canalizarlas a vicente.saona@usm.cl