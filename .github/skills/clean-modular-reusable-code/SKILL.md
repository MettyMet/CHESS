---
name: clean-modular-reusable-code
description: Apply when implementing or reviewing code that involves readability, modular design, component boundaries, or reuse.
---

# Codigo claro, modular y reutilizable

Antes de editar o revisar codigo, lee `PROGRAMMING_GUIDELINES.txt` desde la
raiz del repositorio. Vuelve a consultarlo en cada tarea; no dependas de que su
contenido siga en el contexto de una sesion anterior.

Aplica sus principios con criterio y en el contexto del proyecto:

- Empieza por el requisito y el comportamiento existente; limita los cambios a
  lo necesario.
- Mantén funciones y modulos cohesionados, con interfaces explicitas y detalles
  internos encapsulados.
- Divide cuando ayude a comprender, probar o cambiar el codigo. No fragmentes
  por tamano arbitrario ni introduzcas capas sin necesidad.
- Reutiliza componentes compartidos cuando exista una necesidad concreta y
  estable; evita abstraer prematuramente una unica llamada sencilla.
- Revisa implementaciones y dependencias existentes antes de duplicarlas.
- Conserva errores explicitos, nombres significativos y estilo consistente.
- Valida el cambio con pruebas enfocadas y las comprobaciones del repositorio.

Ejemplo de criterio: extrae una regla usada en varios sitios a un componente
comun si eso evita divergencias; deja local una operacion simple de un solo uso
si extraerla no mejora la claridad ni facilita cambios previsibles.
