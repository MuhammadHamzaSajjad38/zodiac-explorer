document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('zodiac-form');
    const landingView = document.getElementById('landing-view');
    const dashboardView = document.getElementById('dashboard-view');
    const backBtn = document.getElementById('back-btn');
    const submitBtn = document.querySelector('.btn-glow');
    const errorMessage = document.getElementById('error-message');

    // DOM Elements for Result
    const ui = {
        name: document.getElementById('zodiac-name'),
        symbol: document.getElementById('zodiac-symbol'),
        element: document.getElementById('zodiac-element'),
        planet: document.getElementById('zodiac-planet'),
        description: document.getElementById('zodiac-description'),
        strengths: document.getElementById('zodiac-strengths'),
        weaknesses: document.getElementById('zodiac-weaknesses'),
        numbers: document.getElementById('zodiac-numbers'),
        color: document.getElementById('zodiac-color'),
        compatibility: document.getElementById('zodiac-compatibility')
    };

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const birthdate = document.getElementById('birthdate').value;
        if (!birthdate) return;

        errorMessage.className = 'error-hidden';
        errorMessage.textContent = '';
        
        const originalText = submitBtn.textContent;
        submitBtn.style.opacity = '0.7';
        submitBtn.textContent = 'Reading the stars...';

        try {
            const response = await fetch('/api/zodiac', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ date: birthdate })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || 'Failed to fetch zodiac data');
            }

            // Populate Data
            ui.name.textContent = data.name;
            ui.symbol.textContent = data.symbol;
            ui.element.textContent = data.element;
            ui.planet.textContent = data.ruling_planet;
            ui.description.textContent = data.description;
            ui.strengths.textContent = data.strengths;
            ui.weaknesses.textContent = data.weaknesses;
            ui.numbers.textContent = data.lucky_numbers;
            ui.color.textContent = data.lucky_color;
            ui.compatibility.textContent = data.compatibility;

            // Transition UI to Full Page
            landingView.classList.add('hidden');
            setTimeout(() => {
                landingView.style.display = 'none';
                dashboardView.style.display = 'block';
                // Trigger reflow
                void dashboardView.offsetWidth;
                dashboardView.classList.remove('hidden');
            }, 600);
            
        } catch (error) {
            errorMessage.textContent = error.message;
            errorMessage.className = 'error-visible';
        } finally {
            submitBtn.style.opacity = '1';
            submitBtn.textContent = originalText;
        }
    });

    backBtn.addEventListener('click', () => {
        dashboardView.classList.add('hidden');
        
        setTimeout(() => {
            dashboardView.style.display = 'none';
            landingView.style.display = 'flex';
            // Trigger reflow
            void landingView.offsetWidth;
            landingView.classList.remove('hidden');
            
            // Clear input for new search
            document.getElementById('birthdate').value = '';
        }, 800);
    });
});
