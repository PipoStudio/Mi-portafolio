document.addEventListener("DOMContentLoaded", () => {
    inyectarElementos();
    initLoader();
    initCursor();
    initPageTransitions();
    initHeaderBehavior();
    initMobileMenu();
    initRevealAnimations();
});

function inyectarElementos() {
    if (!document.querySelector('.site-loader')) {
        const elementos = `
            <div class="site-loader">
                <h1 class="loader-logo">Amplify<span>.</span></h1>
                <div class="loader-line"></div>
            </div>
            <div class="custom-cursor"></div>
            <div class="page-transition"></div>
        `;
        document.body.insertAdjacentHTML('afterbegin', elementos);
    }
}

function initLoader() {
    const loader = document.querySelector(".site-loader");
    if (!loader) return;
    setTimeout(() => {
        loader.classList.add("hidden");
        setTimeout(() => loader.remove(), 1000); 
    }, 1800);
}

/* ==========================================
   CURSOR CON INERCIA (LERP) Y EFECTO MAGNÉTICO
========================================== */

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

    let interactiveScale = 4;

    let magnifierScale = 1;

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

}



function initPageTransitions() {
    const transitionLayer = document.querySelector(".page-transition");
    if (!transitionLayer) return;
    document.querySelectorAll("a[href]").forEach((link) => {
        link.addEventListener("click", (e) => {
            const href = link.getAttribute("href");
            if (href && !href.startsWith("#") && !href.startsWith("mailto") && link.target !== "_blank") {
                e.preventDefault();
                transitionLayer.classList.add("active");
                setTimeout(() => window.location.href = href, 600);
            }
        });
    });
}

function initHeaderBehavior() {
    const header = document.querySelector(".site-header");
    if (!header) return;
    let lastScroll = 0;
    window.addEventListener("scroll", () => {
        const currentScroll = window.scrollY;
        if (currentScroll > 40) {
            // Negro verdadero con opacidad, en lugar de gris
            header.style.background = "rgba(0, 0, 0, 0.6)";
            header.style.backdropFilter = "blur(12px)";
            header.style.borderBottom = "1px solid rgba(255, 255, 255, 0.05)";
        } else {
            header.style.background = "transparent";
            header.style.backdropFilter = "none";
            header.style.borderBottom = "1px solid transparent";
        }
        header.style.transform = (currentScroll > lastScroll && currentScroll > 120) ? "translateY(-100%)" : "translateY(0%)";
        lastScroll = currentScroll;
    });
}

function initMobileMenu() {
    const btn = document.querySelector(".menu-toggle");
    const nav = document.querySelector(".main-navigation");
    if (!btn || !nav) return;
    btn.addEventListener("click", () => {
        nav.classList.toggle("mobile-active");
        btn.classList.toggle("active");
        document.body.style.overflow = nav.classList.contains("mobile-active") ? "hidden" : "";
    });
}


function initRevealAnimations() {
    const elements = document.querySelectorAll(".fade-up, .fade-left, .fade-right, .scale-in");
    if (!elements.length) return;
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.animationPlayState = "running";
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.1 });
    elements.forEach(el => {
        el.style.animationPlayState = "paused";
        observer.observe(el);
    });
}
