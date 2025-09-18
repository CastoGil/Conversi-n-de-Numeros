# 🐍 Programación 1 — Trabajo Integrador en Python  

**Cátedra:** Programación 1 — TUP (UTN)  
**Unidad:** Listas y estructuras de control.  

---

## 🎯 Objetivos
- Aplicar conceptos de **sistema binario** y **decimal** en un programa práctico.  
- Utilizar **estructuras de control** (`if`, `while`) para validar entradas y ejecutar opciones.  
- Trabajar con **listas** para construir representaciones binarias.  
- Simular la conversión **Decimal ↔ Binario** paso a paso, integrando Matemática y Programación.  
- Practicar validaciones mostrando **mensajes de error claros** ante entradas inválidas.  

---

## 📚 Descripción del programa
El proyecto consiste en un **conversor de números** con menú interactivo:

| Opción | Descripción |
|--------|-------------|
| **1) Decimal → Binario** | Convierte un número decimal entero positivo a su equivalente binario usando divisiones sucesivas por 2. |
| **2) Binario → Decimal** | Convierte un número binario (cadena de 0 y 1) a su equivalente decimal aplicando valor posicional (potencias de 2). |
| **3) Salir** | Finaliza el programa. |

---

## ⚙️ Validaciones incluidas
- **Entrada decimal:** solo se aceptan caracteres `0–9`. Ejemplo inválido: `12a`, `-5`.  
- **Entrada binaria:** solo se aceptan `0` y `1`. Ejemplo inválido: `1021`, `abc`.  
- Mensajes de error amigables guían al usuario cuando se ingresa un dato incorrecto.  

---

## 📂 Archivos del proyecto
| Archivo | Descripción | Ejecutar |
|---------|-------------|----------|
| [conversor_binario.py](./conversor_binario.py) | Código principal del **Conversor Decimal ↔ Binario** con validaciones y comentarios explicativos. | `python conversor_binario.py` |
| [README.md](./README.md) | Documentación del proyecto. | — |

---

## ▶️ Cómo ejecutar
1. Verificá que tenés **Python 3.x** instalado:  
   ```bash
   python --version
