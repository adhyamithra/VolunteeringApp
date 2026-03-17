document.addEventListener('DOMContentLoaded', () => {

    // Predefined events data mapped to their details and icons
    const eventsData = [
        {
            id: 'park_cleaning',
            name: 'Park Cleaning',
            icon: 'ph-tree',
            description: 'Help us keep the city parks clean, green, and safe for everyone. Gloves and trash bags will be provided.'
        },
        {
            id: 'beach_cleaning',
            name: 'Beach Cleaning',
            icon: 'ph-waves',
            description: 'Join the coastal cleanup drive to protect marine life and keep our beaches pristine.'
        },
        {
            id: 'save_nature',
            name: 'Save Nature',
            icon: 'ph-plant',
            description: 'Participate in tree planting drives and awareness campaigns to heal the environment.'
        },
        {
            id: 'anti_bullying',
            name: 'Anti-Bullying',
            icon: 'ph-users-three',
            description: 'Stand up against bullying in schools and communities. Spread awareness, education, and kindness.'
        },
        {
            id: 'animal_shelter',
            name: 'Animal Shelter',
            icon: 'ph-paw-print',
            description: 'Spend time caring for rescue animals, walking dogs, and assisting staff at the local shelter.'
        },
        {
            id: 'elderly_care',
            name: 'Elderly Care',
            icon: 'ph-heart',
            description: 'Visit elderly care homes. Spend time talking, reading, playing games, and building connections.'
        }
    ];

    // DOM Elements
    const programOptionsContainer = document.getElementById('programOptions');
    const detailsText = document.getElementById('eventDetailsText');
    const form = document.getElementById('volunteerForm');
    const customToggle = document.getElementById('enableCustom');
    const customInputWrapper = document.getElementById('customInputWrapper');
    const customInput = document.getElementById('customProgram');
    const modal = document.getElementById('successModal');
    const modalMessage = document.getElementById('modalMessage');
    const closeModal = document.getElementById('closeModal');

    // State
    let selectedProgramId = eventsData[0].id; // Default

    // --- 1. Render Program Cards ---
    function renderCards() {
        programOptionsContainer.innerHTML = ''; // clear
        
        eventsData.forEach(event => {
            const card = document.createElement('div');
            card.className = `program-card ${event.id === selectedProgramId ? 'selected' : ''}`;
            card.dataset.id = event.id;
            
            card.innerHTML = `
                <i class="ph ${event.icon}"></i>
                <span>${event.name}</span>
            `;

            card.addEventListener('click', () => handleCardClick(event.id));
            programOptionsContainer.appendChild(card);
        });

        updateDetailsText();
    }

    // --- 2. Interactivity ---
    function handleCardClick(id) {
        if (customToggle.checked) {
            // If custom is checked, uncheck it to re-enable grid
            customToggle.checked = false;
            toggleCustomInput();
        }

        selectedProgramId = id;
        
        // Update DOM classes
        document.querySelectorAll('.program-card').forEach(card => {
            if (card.dataset.id === id) {
                card.classList.add('selected');
            } else {
                card.classList.remove('selected');
            }
        });

        updateDetailsText();
    }

    function toggleCustomInput() {
        if (customToggle.checked) {
            // Disable grid selection
            document.querySelectorAll('.program-card').forEach(card => card.classList.remove('selected'));
            selectedProgramId = 'custom';
            customInputWrapper.classList.remove('hidden');
            customInput.required = true;
            detailsText.textContent = "You've chosen to enter a custom program. Please type the name above.";
            customInput.focus();
        } else {
            // Re-enable first grid item logically
            selectedProgramId = eventsData[0].id;
            customInputWrapper.classList.add('hidden');
            customInput.required = false;
            customInput.value = '';
            // Reset grid UI
            renderCards(); 
        }
    }

    function updateDetailsText() {
        if (selectedProgramId === 'custom') return; // Handled in toggle
        
        const event = eventsData.find(e => e.id === selectedProgramId);
        if (event) {
            detailsText.style.opacity = 0;
            setTimeout(() => {
                detailsText.textContent = event.description;
                detailsText.style.opacity = 1;
            }, 150); // small fade effect
        }
    }

    // Event Listeners
    customToggle.addEventListener('change', toggleCustomInput);

    // Form Submission (Simulated Backend)
    form.addEventListener('submit', (e) => {
        e.preventDefault();

        // Get Form Data
        const name = document.getElementById('name').value;
        const email = document.getElementById('email').value;
        
        let programName = "";
        if (selectedProgramId === 'custom') {
            programName = customInput.value.trim();
        } else {
            const event = eventsData.find(e => e.id === selectedProgramId);
            programName = event.name;
        }

        // Validate Custom
        if (selectedProgramId === 'custom' && !programName) {
            alert('Please enter a custom program name.');
            return;
        }

        // Show Modal Simulation
        modalMessage.innerHTML = `Thank you, <b>${name}</b>!<br>You have successfully registered to volunteer for <b>${programName}</b>.<br>We have sent a confirmation to ${email}.`;
        modal.classList.remove('hidden');
        
        // Reset form under modal
        form.reset();
        customToggle.checked = false;
        toggleCustomInput(); // resets to default state safely
    });

    closeModal.addEventListener('click', () => {
        modal.classList.add('hidden');
    });

    // Initialize
    renderCards();
    detailsText.style.transition = "opacity 0.2s ease"; // for smooth text updates
});
