import os
import re
from pathlib import Path

# =========================================================
# CONFIG
# =========================================================

PROJECT_ROOT = r"C:\Users\Douglas Osorio 666\Documents\Amplify-chat-main (1)\Amplify-chat-main\Amplify_Limpio"

JS_FILE = os.path.join(PROJECT_ROOT, "js", "app.js")
CSS_FILE = os.path.join(PROJECT_ROOT, "css", "components.css")

# =========================================================
# NEW CINEMATIC CURSOR JS
# =========================================================

NEW_CURSOR_FUNCTION = r'''
function initCursor() {

    const cursor = document.querySelector(".custom-cursor");

    if (!cursor) return;

    /* =========================================================
       STATE
    ========================================================= */

    let mouseX = window.innerWidth / 2;
    let mouseY = window.innerHeight / 2;

    let currentX = mouseX;
    let currentY = mouseY;

    let zoomLevel = 250;

    let activeImage = null;

    let isZoomMode = false;

    /* =========================================================
       TARGETS
    ========================================================= */

    const imageSelectors =
        ".portfolio-image, .hero-image-main, .area-image";

    const imageElements =
        document.querySelectorAll(imageSelectors);

    const interactiveElements =
        document.querySelectorAll(
            "a, button, .hover-lift, h1, h2, h3, .marquee"
        );

    /* =========================================================
       MOUSE TRACKING
    ========================================================= */

    window.addEventListener("mousemove", (e) => {

        mouseX = e.clientX;
        mouseY = e.clientY;

    });

    /* =========================================================
       ANIMATION LOOP
    ========================================================= */

    function animateCursor() {

        currentX += (mouseX - currentX) * 0.12;
        currentY += (mouseY - currentY) * 0.12;

        cursor.style.left = currentX + "px";
        cursor.style.top = currentY + "px";

        if (activeImage) {

            const rect =
                activeImage.getBoundingClientRect();

            const relativeX =
                ((currentX - rect.left) / rect.width) * 100;

            const relativeY =
                ((currentY - rect.top) / rect.height) * 100;

            cursor.style.backgroundPosition =
                `${relativeX}% ${relativeY}%`;

        }

        requestAnimationFrame(animateCursor);
    }

    animateCursor();

    /* =========================================================
       INTERACTIVE TEXT/BUTTONS
    ========================================================= */

    interactiveElements.forEach((el) => {

        el.addEventListener("mouseenter", () => {

            if (isZoomMode) return;

            cursor.classList.add("active");

            const rect = el.getBoundingClientRect();

            const size =
                Math.min(
                    Math.max(rect.height * 0.9, 70),
                    140
                );

            cursor.style.setProperty(
                "--cursor-size",
                `${size}px`
            );

        });

        el.addEventListener("mouseleave", () => {

            if (isZoomMode) return;

            cursor.classList.remove("active");

            cursor.style.removeProperty(
                "--cursor-size"
            );

        });

    });

    /* =========================================================
       IMAGE MAGNIFIER
    ========================================================= */

    imageElements.forEach((el) => {

        el.addEventListener("mouseenter", () => {

            activeImage = el;

            isZoomMode = true;

            cursor.classList.add("zoom-mode");

            cursor.classList.remove("active");

            const rect = el.getBoundingClientRect();

            const image =
                el.querySelector("img");

            let cursorSize =
                Math.min(
                    Math.max(rect.width * 0.12, 140),
                    220
                );

            cursor.style.setProperty(
                "--cursor-size",
                `${cursorSize}px`
            );

            cursor.style.setProperty(
                "--zoom-level",
                `${zoomLevel}%`
            );

            if (image) {

                cursor.style.backgroundImage =
                    `url(${image.src})`;

            }

            cursor.style.backgroundRepeat =
                "no-repeat";

        });

        el.addEventListener("mouseleave", () => {

            activeImage = null;

            isZoomMode = false;

            cursor.classList.remove("zoom-mode");

            cursor.style.backgroundImage = "none";

            cursor.style.removeProperty(
                "--cursor-size"
            );

        });

    });

    /* =========================================================
       ZOOM WITH WHEEL
    ========================================================= */

    window.addEventListener(
        "wheel",
        (e) => {

            if (!isZoomMode) return;

            e.preventDefault();

            zoomLevel += e.deltaY * -0.08;

            zoomLevel =
                Math.max(
                    200,
                    Math.min(400, zoomLevel)
                );

            cursor.style.setProperty(
                "--zoom-level",
                `${zoomLevel}%`
            );

        },
        { passive: false }
    );

    /* =========================================================
       MAGNETIC BUTTONS
    ========================================================= */

    document.querySelectorAll(
        ".primary-button, .header-cta, .secondary-button"
    ).forEach((el) => {

        el.addEventListener("mousemove", (e) => {

            const rect =
                el.getBoundingClientRect();

            const x =
                e.clientX -
                rect.left -
                rect.width / 2;

            const y =
                e.clientY -
                rect.top -
                rect.height / 2;

            el.style.transform =
                `translate(${x * 0.25}px, ${y * 0.25}px)`;

        });

        el.addEventListener("mouseleave", () => {

            el.style.transform =
                `translate(0px, 0px)`;

        });

    });

}
'''

# =========================================================
# NEW CINEMATIC CURSOR CSS
# =========================================================

NEW_CURSOR_CSS = r'''
/* =========================================================
   CUSTOM CURSOR — CINEMATIC MAGNIFIER
========================================================= */

.custom-cursor {

    position: fixed;

    top: 0;
    left: 0;

    width: 18px;
    height: 18px;

    border-radius: 50%;

    pointer-events: none;

    z-index: 999999;

    transform: translate(-50%, -50%);

    background: #ffffff;

    opacity: 1;

    mix-blend-mode: normal;

    overflow: hidden;

    backdrop-filter: blur(20px);

    border:
        1px solid rgba(255,255,255,0.22);

    transition:
        width 0.35s cubic-bezier(0.16, 1, 0.3, 1),
        height 0.35s cubic-bezier(0.16, 1, 0.3, 1),
        background 0.35s ease,
        border 0.35s ease,
        opacity 0.35s ease;

    will-change:
        left,
        top,
        width,
        height,
        background-position,
        background-size;
}

/* =========================================================
   TEXT / BUTTON MODE
========================================================= */

.custom-cursor.active {

    width:
        var(--cursor-size, 90px);

    height:
        var(--cursor-size, 90px);

    background: #ffffff;

    mix-blend-mode: difference;
}

/* =========================================================
   CINEMATIC MAGNIFIER MODE
========================================================= */

.custom-cursor.zoom-mode {

    width:
        var(--cursor-size, 180px);

    height:
        var(--cursor-size, 180px);

    border:
        1px solid rgba(255,255,255,0.15);

    background-color:
        rgba(255,255,255,0.06);

    background-size:
        var(--zoom-level, 250%);

    background-repeat:
        no-repeat;

    background-position:
        center;

    mix-blend-mode: normal;

    box-shadow:
        0 10px 40px rgba(0,0,0,0.25),
        inset 0 0 0 1px rgba(255,255,255,0.04);
}
'''

# =========================================================
# READ FILES
# =========================================================

with open(JS_FILE, "r", encoding="utf-8") as f:
    js_content = f.read()

with open(CSS_FILE, "r", encoding="utf-8") as f:
    css_content = f.read()

# =========================================================
# REPLACE initCursor()
# =========================================================

js_pattern = r'function initCursor\(\)\s*\{.*?\n\}'

js_content_new = re.sub(
    js_pattern,
    NEW_CURSOR_FUNCTION.strip(),
    js_content,
    flags=re.DOTALL
)

# =========================================================
# REPLACE CURSOR CSS SECTION
# =========================================================

css_pattern = (
    r'/\* =========================================================\s*'
    r'CUSTOM CURSOR.*?'
    r'NOISE OVERLAY'
)

match = re.search(css_pattern, css_content, flags=re.DOTALL)

if match:

    replacement = (
        NEW_CURSOR_CSS.strip()
        + "\n\n/* =========================================================\n"
        + "   NOISE OVERLAY"
    )

    css_content_new = re.sub(
        css_pattern,
        replacement,
        css_content,
        flags=re.DOTALL
    )

else:
    raise Exception(
        "No se encontró la sección del cursor en components.css"
    )

# =========================================================
# SAVE
# =========================================================

with open(JS_FILE, "w", encoding="utf-8") as f:
    f.write(js_content_new)

with open(CSS_FILE, "w", encoding="utf-8") as f:
    f.write(css_content_new)

print("\n========================================")
print("CINEMATIC MAGNIFIER INSTALADO")
print("========================================")
print("✔ app.js actualizado")
print("✔ components.css actualizado")
print("✔ rayos X corregido")
print("✔ zoom sincronizado")
print("✔ scroll-to-zoom activo")
print("✔ macro magnifier premium activo")
print("========================================")