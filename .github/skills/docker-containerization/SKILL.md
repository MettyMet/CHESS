---
name: docker-containerization
description: Use when creating, reviewing, debugging, or documenting Dockerfiles, images, containers, networks, volumes, or Docker Compose.
---

# Docker y contenedores

Antes de trabajar con Docker en este repositorio, lee `DOCKER_GUIDELINES.txt`
desde la raiz. Consulta la guia en cada tarea; no dependas de contenido retenido
en una sesion anterior.

Procedimiento:

1. Confirma que Docker forma parte del requisito y revisa los archivos,
   dependencias y comandos de ejecucion existentes.
2. Elige la unidad de contenedor y sus limites: imagen, proceso principal,
   configuracion, puertos, red y datos persistentes.
3. Sigue las pautas del TXT para construir, conectar y persistir datos con el
   minimo de configuracion necesaria.
4. Comprueba la compatibilidad con la version instalada de Docker Compose y no
   copies mecanicamente comandos antiguos del video.
5. Valida la configuracion, ejecuta el flujo que puedas verificar y comunica
   cualquier limitacion del entorno.

Presta especial atencion a secretos, puertos publicados y operaciones que
eliminen datos. No publiques servicios innecesarios, no uses credenciales de
ejemplo y confirma el impacto antes de eliminar volumenes.

Ejemplo de criterio: para una aplicacion y una base de datos en Compose, conecta
la aplicacion al nombre del servicio de la base de datos por la red interna;
publica el puerto de la base al host solo si el usuario lo necesita, y usa un
volumen nombrado si los datos deben sobrevivir al reemplazo del contenedor.
