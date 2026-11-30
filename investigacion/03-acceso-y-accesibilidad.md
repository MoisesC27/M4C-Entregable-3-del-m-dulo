# Investigación 03 — Accesibilidad, decisiones y control de acceso

En una aplicación de decisiones, la accesibilidad responde **¿puede interpretar la persona autorizada esta información?** y la autorización **¿puede la persona ejecutar esta operación?**. No son equivalentes.

- WCAG 2.2 AA: relación de contraste por contexto, no un juicio visual; validar colores relevantes en la versión real.
- Paleta para daltonismo: comprobar protanopía y deuteranopía en todos los estados, no solo una gráfica; usar nombres y valores además de colores.
- Roles: la diferencia visual por perfil no sustituye la protección al guardar datos sensibles; Anna controla umbral, Laura y Armando no.
- Evidencia: combinación de pipeline contrastes, capturas de estados, matriz, prueba `PermissionError` y limitaciones.

**Fuentes:** WCAG 2.2 W3C https://www.w3.org/TR/WCAG22/ ; Nielsen Norman Group https://www.nngroup.com/articles/visual-hierarchy-ux-definition/
