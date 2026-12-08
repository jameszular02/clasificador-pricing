# Clasificador de solicitudes del buzón de Pricing

Proyecto Final CIA002 – Introducción a la Inteligencia Artificial, Universidad Creativa.
Equipo: James Loría, Natalia Quesada, Meryan Solano y Daniela Vega.

App en Streamlit que sugiere la categoría de un correo del buzón de Pricing con el **enfoque A**: TF-IDF + Naive Bayes, entrenado en Google Colab con scikit-learn 1.6.1. Las categorías son **Soporte de Sistemas**, **Cambios de Precio**, **Deals y Programas** y **Pricing Issues**.

Todos los correos usados para entrenar son inventados (sintéticos). No hay datos reales de ninguna empresa.

## Cómo abrir la app en GitHub Codespaces

1. Botón verde **<> Code → Codespaces → Create codespace on main** (o abrir el Codespace que ya existe).
2. Esperar 2 o 3 minutos. El Codespace instala las librerías y arranca la app solo.
3. La app se abre en una pestaña de vista previa. Si no aparece: pestaña **PORTS** → puerto **8501** → ícono del globo.
4. Si la app no arrancó, en la terminal escribir: `streamlit run app.py`

## Cómo correrla en una computadora con Python

```
pip install -r requirements.txt
streamlit run app.py
```

## Correos para la demo

| Correo | Resultado esperado |
| --- | --- |
| Vendavo Access Issue. I can’t log in to Vendavo this morning. It keeps saying my password is incorrect, even after I reset it. | Soporte de Sistemas |
| Price Does Not Match the Quote. The price showing on the customer’s order does not match the approved quote. Could you investigate what is causing the difference? | Pricing Issues |
| Prices Not Showing. I don’t see any prices in the tool. Is my acces set up correctly? | Cambios de Precio (**error del modelo**: debería ser Soporte de Sistemas; "acces" está mal escrito) |

## Archivos

- `app.py`: la interfaz.
- `modelo.joblib`: el modelo entrenado en Colab.
- `requirements.txt`: librerías, con scikit-learn fijado en la misma versión de Colab.
- `.devcontainer/devcontainer.json`: configuración para que Codespaces instale todo y arranque la app solo.
