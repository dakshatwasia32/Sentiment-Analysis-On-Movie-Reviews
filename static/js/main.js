// 🎯 MAIN JAVASCRIPT - All 5 Pages Logic

let currentTaskId = null;

// DOM Elements
const movieInput = document.getElementById('movieInput');
const analyzeBtn = document.getElementById('analyzeBtn');
const loadingOverlay = document.getElementById('loadingOverlay');
const progressText = document.getElementById('progressText');
const progressFill = document.getElementById('progressFill');

// 1. Movie Selection
function selectMovie(movieName) {
    movieInput.value = movieName;
    movieInput.focus();
    setTimeout(() => analyzeMovie(), 500);
}

// 2. Analyze Movie
function analyzeMovie() {
    const movieName = movieInput.value.trim();
    if (!movieName) {
        alert('Please enter a movie name!');
        return;
    }

    // Show loading
    loadingOverlay.classList.remove('hidden');
    analyzeBtn.disabled = true;
    analyzeBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Analyzing...';

    // Send request
    fetch('/analyze', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ movie_name: movieName })
    })
    .then(res => res.json())
    .then(data => {
        if (data.error) {
            alert(data.error);
            resetUI();
            return;
        }
        currentTaskId = data.task_id;
        pollStatus(currentTaskId);
    });
}

// 3. Poll Status
function pollStatus(taskId) {
    const interval = setInterval(() => {
        fetch(`/status/${taskId}`)
        .then(res => res.json())
        .then(status => {
            updateProgress(status);
            
            if (status.status === 'completed') {
                clearInterval(interval);
                window.location.href = `/results/${taskId}`;
            } else if (status.status === 'error') {
                clearInterval(interval);
                alert('Analysis failed: ' + status.message);
                resetUI();
            }
        });
    }, 500);
}

// 4. Update Progress
function updateProgress(status) {
    progressText.textContent = status.message || 'Processing...';
    progressFill.style.width = status.progress + '%';
    
    // Website progress (if available)
    if (status.scrapers) {
        let scraperStatus = '';
        for (let site in status.scrapers) {
            const s = status.scrapers[site];
            const emoji = s.status === 'completed' ? '✅' : s.status === 'failed' ? '❌' : '⏳';
            scraperStatus += `${emoji} ${site}\n`;
        }
        progressText.textContent += `\n${scraperStatus}`;
    }
}

// 5. Reset UI
function resetUI() {
    loadingOverlay.classList.add('hidden');
    analyzeBtn.disabled = false;
    analyzeBtn.innerHTML = '<i class="fas fa-search"></i> Analyze Now';
}

// 6. Results Page Functions
function analyzeAgain() {
    window.location.href = '/';
}

// 7. Popular Movies Animation
document.querySelectorAll('.movie-btn').forEach((btn, i) => {
    btn.style.animationDelay = `${i * 0.1}s`;
});

// 8. Recent Analysis (Static for demo)
function loadRecent() {
    const recentGrid = document.querySelector('.recent-grid');
    const recentMovies = [
        { name: 'Oppenheimer', reviews: 127, score: 68 },
        { name: 'Barbie', reviews: 89, score: 72 }
    ];
    
    recentGrid.innerHTML = recentMovies.map(movie => `
        <div class="recent-card">
            <h4>${movie.name}</h4>
            <div class="recent-stats">
                <span>${movie.reviews} reviews</span>
                <span>${movie.score}% Positive</span>
            </div>
        </div>
    `).join('');
}

// 9. Initialize
if (document.querySelector('.recent-section')) {
    loadRecent();
}

// 10. Enter key support
movieInput?.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') analyzeMovie();
});

// 11. Stats page interactions
//document.querySelectorAll('.model-card')?.forEach(card => {
    //card.addEventListener('click', () => {
        //document.querySelector('.model-card.active')?.classList.remove('active');
        //card.classList.add('active');
    //});
//});

// 12. Smooth scrolling
document.querySelectorAll('a[href^="#"]')?.forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        document.querySelector(this.getAttribute('href')).scrollIntoView({
            behavior: 'smooth'
        });
    });
});