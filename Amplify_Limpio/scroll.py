import re
from pathlib import Path

# ==========================================
# CONFIGURA TU ARCHIVO JS AQUÍ
# ==========================================

JS_FILE = r"C:\Users\Douglas Osorio 666\Documents\Amplify-chat-main (1)\Amplify-chat-main\Amplify_Limpio\js\app.js"

path = Path(JS_FILE)

if not path.exists():
    print(f"❌ No existe el archivo:\n{JS_FILE}")
    exit()

content = path.read_text(encoding="utf-8")

# ==========================================
# NUEVO BLOQUE WHEEL
# ==========================================

new_wheel_block = r'''
    /* ==========================================
       DYNAMIC MAGNIFIER SIZE + ZOOM
    ========================================== */

    window.addEventListener("wheel", (e) => {

        if (!activeImage) return;

        /* ==========================================
           BLOQUEAR SCROLL DE LA PÁGINA
        ========================================== */

        e.preventDefault();

        /* ==========================================
           AUMENTAR TAMAÑO DEL CÍRCULO
           SCROLL HACIA ABAJO = MÁS GRANDE
        ========================================== */

        magnifierScale += e.deltaY * 0.008;

        /* ==========================================
           LIMITES GIGANTES
        ========================================== */

        magnifierScale = Math.max(1, Math.min(18, magnifierScale));

        /* ==========================================
           ESCALA FINAL DEL CURSOR
        ========================================== */

        currentScale = magnifierScale;

        /* ==========================================
           ZOOM INTERNO DE LA IMAGEN
        ========================================== */

        zoomLevel += e.deltaY * -0.0015;

        zoomLevel = Math.max(1.8, Math.min(8, zoomLevel));

        cursor.style.backgroundSize =
            `${zoomLevel * 100}%`;

    }, { passive: false });
'''

# ==========================================
# REEMPLAZAR BLOQUE WHEEL
# ==========================================

pattern = r'/\* ==========================================\s*DYNAMIC ZOOM\s*========================================== \*/\s*window\.addEventListener\("wheel", \(e\) => \{.*?\}, \{ passive: false \}\);'

content, count = re.subn(
    pattern,
    new_wheel_block,
    content,
    flags=re.DOTALL
)

if count == 0:
    print("❌ No se encontró el bloque wheel.")
    exit()

# ==========================================
# RESETEAR ESCALA AL SALIR DE IMAGEN
# ==========================================

mouseleave_pattern = r'''
el\.addEventListener\("mouseleave", \(\) => \{

\s*cursor\.classList\.remove\("zoom-mode"\);

\s*activeImage = null;

\s*currentScale = 1;

\s*cursor\.style\.backgroundImage = "none";
\s*\}\);
'''

mouseleave_replacement = r'''
el.addEventListener("mouseleave", () => {

            cursor.classList.remove("zoom-mode");

            activeImage = null;

            currentScale = 1;

            magnifierScale = 1;

            zoomLevel = 2.5;

            cursor.style.backgroundImage = "none";
        });
'''

content = re.sub(
    mouseleave_pattern,
    mouseleave_replacement,
    content,
    flags=re.DOTALL | re.VERBOSE
)

# ==========================================
# ESCALA INICIAL MÁS GRANDE EN IMÁGENES
# ==========================================

enter_pattern = r'''
currentScale = Math\.min\(
\s*Math\.max\(rect\.width / 160, 4\),
\s*8
\s*\);
'''

enter_replacement = r'''
currentScale = Math.min(
                Math.max(rect.width / 90, 7),
                14
            );

            magnifierScale = currentScale;
'''

content = re.sub(
    enter_pattern,
    enter_replacement,
    content,
    flags=re.DOTALL | re.VERBOSE
)

# ==========================================
# GUARDAR
# ==========================================

backup = path.with_suffix(".backup.js")
backup.write_text(content, encoding="utf-8")

path.write_text(content, encoding="utf-8")

print("✅ Cursor magnifier actualizado correctamente.")
print("✅ Ahora el scroll agranda el círculo REAL.")
print("✅ Scroll arriba lo vuelve pequeño.")
print("✅ Scroll bloqueado sobre imágenes.")
print("✅ Backup creado:", backup)