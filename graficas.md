code docs/cierre-observaciones.md# Fichas de visualizaciones - Equipo 4 AIRLINCOLN

Documentacion generada a partir de core/content.py.

Cada ficha relaciona una visualizacion con la pregunta de negocio,
el usuario, la decision y las limitaciones del resultado.

## 1. Costo esperado por boletos extra

- **Pregunta:** ¿Con cuántos boletos extra el costo esperado es mínimo?
- **Usuario:** Laura
- **Variables:** Boletos extra (0…k), costo esperado en MXN, probabilidad de negar abordaje
- **Tipo de visualizacion:** Línea con punto óptimo y zonas de riesgo
- **Justificacion:** Los boletos extra tienen un orden continuo y la curva muestra el intercambio entre vacíos y negados.
- **Alternativa descartada:** Barras por cada k: ocultan la forma de la curva y el mínimo.
- **Decision:** Elegir la sobreventa y ver cuánto cuesta desviarse del óptimo.
- **Limitaciones:** Simulación sobre tipos de vuelo aproximados; costos son entradas del usuario; supone que todos los boletos se venden.

## 2. Mapa de riesgo día × horario

- **Pregunta:** ¿Qué combinaciones de día y horario tienen más no-show?
- **Usuario:** Laura
- **Variables:** Departure_Day, Departure_Hour, No_Show (filtros: hub, destino)
- **Tipo de visualizacion:** Mapa de calor de tasas agregadas
- **Justificacion:** Resume 21 combinaciones con su tasa y denominador sin superponer puntos.
- **Alternativa descartada:** Dispersión de pasajeros individuales: superposición masiva (Bloque B).
- **Decision:** Detectar dónde revisar la política de sobreventa.
- **Limitaciones:** Tasas históricas observadas; grupos con n < 30 suprimidos; no implica causa.

## 3. Combinaciones con mayor tasa histórica

- **Pregunta:** ¿Qué tipos de vuelo concentran más ausencias?
- **Usuario:** Laura
- **Variables:** Día, horario, hub, destino, No_Show
- **Tipo de visualizacion:** Tabla ordenada con n, ausencias, tasa e IC 95%
- **Justificacion:** Necesita valores exactos y denominadores para comparar.
- **Alternativa descartada:** Ranking solo por tasa sin n: confunde grupos pequeños con evidencia sólida.
- **Decision:** Elegir qué tipo de vuelo simular primero.
- **Limitaciones:** Una tasa alta no es por sí misma una recomendación de sobrevender.

## 4. Tasa observada por segmento

- **Pregunta:** ¿Qué segmentos faltan más que el promedio?
- **Usuario:** Armando
- **Variables:** Clase, compra, viajero frecuente, negocios, conexión, clima, destino, horario; No_Show
- **Tipo de visualizacion:** Barras horizontales ordenadas con línea del promedio
- **Justificacion:** Comparación directa entre segmentos con etiqueta de valor, n y diferencia en puntos.
- **Alternativa descartada:** Pastel por segmento: no compara tasas de grupos de distinto tamaño.
- **Decision:** Elegir segmentos a intervenir.
- **Limitaciones:** Asociación histórica, no causa; los segmentos se traslapan.

## 5. Peso de cada variable en el modelo

- **Pregunta:** ¿Qué variables usa más el modelo para separar el riesgo?
- **Usuario:** Armando, Anna
- **Variables:** Coeficientes de la regresión logística (rango por variable)
- **Tipo de visualizacion:** Barras horizontales ordenadas
- **Justificacion:** Muestra la importancia del modelo, distinta de la tasa observada.
- **Alternativa descartada:** Tabla de coeficientes: difícil de comparar a simple vista.
- **Decision:** Entender qué información pesa en las alertas.
- **Limitaciones:** Importancia en log-odds; no es efecto causal.

## 6. Factores del pasajero

- **Pregunta:** ¿Qué sube o baja el riesgo de este perfil?
- **Usuario:** Armando
- **Variables:** Contribución en log-odds de cada variable frente al pasajero promedio de entrenamiento
- **Tipo de visualizacion:** Barras divergentes
- **Justificacion:** En una regresión logística la contribución es exacta y suma la diferencia frente al promedio.
- **Alternativa descartada:** Velocímetro de probabilidad: no explica el porqué.
- **Decision:** Elegir la intervención según el factor dominante.
- **Limitaciones:** Explica al modelo, no la realidad del pasajero; correlación, no causa.

## 7. Comparación de modelos

- **Pregunta:** ¿Qué modelo separa mejor y es confiable?
- **Usuario:** Anna
- **Variables:** AUC, precision, recall, F1, KS, Brier, ECE por modelo y partición
- **Tipo de visualizacion:** Tabla + puntos de AUC con IC 95%
- **Justificacion:** Métricas exactas por partición y la incertidumbre de la diferencia.
- **Alternativa descartada:** Barras de AUC desde cero: diferencias de milésimas parecen iguales o se exageran al truncar.
- **Decision:** Elegir el modelo con evidencia, no por una diferencia mínima.
- **Limitaciones:** IC por bootstrap sobre 1,000 pasajeros de prueba.

## 8. Calibración

- **Pregunta:** ¿Las probabilidades coinciden con lo que pasó?
- **Usuario:** Anna, Laura
- **Variables:** Probabilidad media prevista y tasa real por rango de probabilidad (prueba)
- **Tipo de visualizacion:** Puntos sobre diagonal
- **Justificacion:** La diagonal es la referencia directa de calibración perfecta.
- **Alternativa descartada:** Histograma de probabilidades: no compara con la realidad.
- **Decision:** Decidir si el simulador puede sumar probabilidades.
- **Limitaciones:** Rangos con pocos pasajeros son inestables (se muestra n).

## 9. Intercambio de umbral

- **Pregunta:** ¿Cuántos no-shows detecto y cuántas falsas alarmas genero?
- **Usuario:** Anna, Armando
- **Variables:** Recall, precision y % de alertas por umbral
- **Tipo de visualizacion:** Líneas por umbral con marcador del valor elegido
- **Justificacion:** El umbral es continuo y la gráfica muestra el intercambio.
- **Alternativa descartada:** Curva ROC: no muestra el umbral ni las falsas alarmas en conteos.
- **Decision:** Fijar el umbral de alerta.
- **Limitaciones:** Depende de la partición elegida; prueba se usa solo para evaluar.

## 10. Matriz de confusión

- **Pregunta:** ¿Cómo se reparten los pasajeros con el umbral elegido?
- **Usuario:** Anna
- **Variables:** Verdaderos/falsos positivos y negativos
- **Tipo de visualizacion:** Matriz 2×2 con conteos
- **Justificacion:** Conteos exactos que suman el total evaluado.
- **Alternativa descartada:** Solo porcentajes: ocultan el tamaño del conjunto.
- **Decision:** Validar el costo operativo de las alertas.
- **Limitaciones:** Corresponde solo a la partición indicada.

## 11. Diagnóstico por segmento

- **Pregunta:** ¿Dónde funciona bien el modelo y dónde es incierto?
- **Usuario:** Anna
- **Variables:** AUC y recall por segmento en prueba, n y positivos
- **Tipo de visualizacion:** Tabla con estado de confianza
- **Justificacion:** Valores exactos con su base.
- **Alternativa descartada:** Mapa de calor: sugiere precisión donde hay pocos positivos.
- **Decision:** Decidir dónde usar alertas con cautela.
- **Limitaciones:** Segmentos con menos de 10 positivos se marcan inciertos.

## 12. Estabilidad (PSI)

- **Pregunta:** ¿Cambiaron las distribuciones entre entrenamiento y evaluación?
- **Usuario:** Anna
- **Variables:** Distribución de cada variable en entrenamiento vs. validación+prueba
- **Tipo de visualizacion:** Tabla con estado
- **Justificacion:** Pocas variables; los valores exactos importan.
- **Alternativa descartada:** Gráfica de distribuciones por variable: demasiadas gráficas.
- **Decision:** Vigilar degradación y decidir reentrenar.
- **Limitaciones:** Sin fechas no se puede medir deriva en el tiempo, solo entre particiones.
