from pathlib import Path
import re

PROJECT = Path(r"C:\Users\Douglas Osorio 666\Documents\Amplify-chat-main (1)\Amplify-chat-main\Amplify_Limpio")

js_file = PROJECT / "js" / "app.js"

content = js_file.read_text(encoding="utf-8")

new_function = r'''
function initCursor() {

    const cursor = document.querySelector(".custom-cursor");

    if (!cursor) return;

    /* ==========================================
       BASE
    ========================================== */

    let mouseX = window.innerWidth / 2;
    let mouseY = window.innerHeight / 2;

    let currentX = mouseX;
    let currentY = mouseY;

    let currentScale = 1;

    let zoomLevel = 2.5;

    let activeImage = null;

    /* ==========================================
       LERP
    ========================================== */

    function animateCursor() {

        currentX += (mouseX - currentX) * 0.14;
        currentY += (mouseY - currentY) * 0.14;

        cursor.style.left = currentX + "px";
        cursor.style.top = currentY + "px";

        cursor.style.transform =
            `translate(-50%, -50%) scale(${currentScale})`;

        /* ==========================================
           MAGNIFIER POSITION
        ========================================== */

        if (activeImage) {

            const rect = activeImage.getBoundingClientRect();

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

    /* ==========================================
       TRACK REAL MOUSE
    ========================================== */

    window.addEventListener("mousemove", (e) => {

        mouseX = e.clientX;
        mouseY = e.clientY;
    });

    /* ==========================================
       INTERACTIVE ELEMENTS
    ========================================== */

    const interactiveElements = document.querySelectorAll(
        "a, button, .hover-lift, h1, h2, h3, .marquee"
    );

    interactiveElements.forEach((el) => {

        el.addEventListener("mouseenter", () => {

            cursor.classList.remove("zoom-mode");

            activeImage = null;

            cursor.style.backgroundImage = "none";

            cursor.classList.add("active");

            const rect = el.getBoundingClientRect();

            currentScale = Math.min(
                Math.max(rect.height / 18, 3),
                6
            );
        });

        el.addEventListener("mouseleave", () => {

            cursor.classList.remove("active");

            currentScale = 1;

            if (
                el.classList.contains('primary-button') ||
                el.classList.contains('header-cta') ||
                el.classList.contains('secondary-button')
            ) {

                el.style.transform = `translate(0px, 0px)`;
            }
        });

        /* ==========================================
           MAGNETISM
        ========================================== */

        if (
            el.classList.contains('primary-button') ||
            el.classList.contains('header-cta') ||
            el.classList.contains('secondary-button')
        ) {

            el.addEventListener("mousemove", (e) => {

                const rect = el.getBoundingClientRect();

                const x =
                    e.clientX - rect.left - rect.width / 2;

                const y =
                    e.clientY - rect.top - rect.height / 2;

                el.style.transform =
                    `translate(${x * 0.25}px, ${y * 0.25}px)`;
            });
        }
    });

    /* ==========================================
       IMAGE MAGNIFIER
    ========================================== */

    const imageElements = document.querySelectorAll(
        ".portfolio-image, .hero-image-main, .area-image"
    );

    imageElements.forEach((el) => {

        el.addEventListener("mouseenter", () => {

            cursor.classList.remove("active");

            cursor.classList.add("zoom-mode");

            activeImage = el;

            const rect = el.getBoundingClientRect();

            currentScale = Math.min(
                Math.max(rect.width / 160, 4),
                8
            );

            const image = el.querySelector("img");

            if (image) {

                cursor.style.backgroundImage =
                    `url(${image.src})`;

                cursor.style.backgroundRepeat =
                    "no-repeat";

                cursor.style.backgroundSize =
                    `${zoomLevel * 100}%`;
            }
        });

        el.addEventListener("mouseleave", () => {

            cursor.classList.remove("zoom-mode");

            activeImage = null;

            currentScale = 1;

            cursor.style.backgroundImage = "none";
        });
    });

    /* ==========================================
       DYNAMIC ZOOM
    ========================================== */

    window.addEventListener("wheel", (e) => {

        if (!activeImage) return;

        e.preventDefault();

        zoomLevel += e.deltaY * -0.001;

        zoomLevel = Math.max(1.5, Math.min(6, zoomLevel));

        cursor.style.backgroundSize =
            `${zoomLevel * 100}%`;

    }, { passive: false });
}
'''

pattern = r'function initCursor\(\)\s*\{[\s\S]*?\n\}(\nfunction initPageTransitions)'

replacement = new_function + r'\n\n\1'

updated = re.sub(pattern, replacement, content)

js_file.write_text(updated, encoding="utf-8")

print("✅ Cursor system reemplazado correctamente.")