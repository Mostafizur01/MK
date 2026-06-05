document.addEventListener('DOMContentLoaded', () => {
    const menuBtn = document.getElementById('menu-btn');
    const mobileMenu = document.getElementById('mobile-menu');

    if (menuBtn && mobileMenu) {
        
        menuBtn.addEventListener('click', () => {
            if (mobileMenu.classList.contains('hidden')) {
                mobileMenu.classList.remove('hidden');
                
                gsap.fromTo(mobileMenu, 
                    { opacity: 0, y: -20 }, 
                    { opacity: 1, y: 0, duration: 0.4, ease: "power2.out" }
                );
            } else {
                gsap.to(mobileMenu, { 
                    opacity: 0, 
                    y: -20, 
                    duration: 0.3, 
                    onComplete: () => mobileMenu.classList.add('hidden') 
                });
            }
        });

    } else {
        console.error("HTML Elements missing: Check if IDs 'menu-btn' and 'mobile-menu' exist.");
    }

    const phrases = JSON.parse(document.getElementById('phrases-data').textContent);
    
    const textElement = document.getElementById('typing-text');
    let phraseIndex = 0;
    let charIndex = 0;
    let isDeleting = false;

    function type() {
        const currentPhrase = phrases[phraseIndex];
    }
    type();
});