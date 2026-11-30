# Investigación 01 — Jerarquía visual y decisiones de AIRLINCOLN

**Fuente:** Gordon, K. (2021). *Visual Hierarchy in UX: Definition*. Nielsen Norman Group. https://www.nngroup.com/articles/visual-hierarchy-ux-definition/

El principio relevante no es poner elementos grandes porque se ven atractivos, sino priorizar aquello que la persona necesita para tomar una decisión.

| Hallazgo de diseño | Decisión verificable en AIRLINCOLN | Evidencia en el producto |
|---|---|---|
| La escala visual dirige la primera mirada | Mostrar sobreventa recomendada y costos antes del detalle | Laura: `sim-hero` y KPIs en `ui/component/index.html` |
| La agrupación facilita comparar información relacionada | Dar a Armando acciones y después lista de pasajeros | Armando: `g-contact`, `c-actions`, `c-body` |
| La proximidad une control y resultado | Ubicar el control de umbral junto a detección/falsas alarmas | Anna: `g-alert`, `a-thr`, `a-vp`, `a-fp` |
| El orden guía de resultado a decisión | Encabezado pregunta → gráfico → control/tabla | Tres perfiles: preguntas `h2` y secciones |
| El color no debe codificar una categoría por sí solo | Añadir nombres, porcentajes y texto explícito Alerta/Sin alerta | Revisar todos los perfiles; capturas protanopía/deuteranopía |

**Pendiente de validación:** comparación con el mockup real del 21 de octubre y capturas de la app actual. Esta investigación constituye fundamentación, no evidencia automática de que todos los contrastes o estados cumplen.
