function showTab(tabId) {
    // Hide all tab content
    document.querySelectorAll('.tab-content').forEach(content => {
        content.classList.add('hidden');
    });

    // Remove active class from all buttons
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });

    // Show selected tab and set button as active
    document.getElementById(tabId).classList.remove('hidden');
    event.currentTarget.classList.add('active');
}

// Format seconds to HH:MM:SS
function formatTime(seconds) {
    const hrs = Math.floor(seconds / 3600);
    const mins = Math.floor((seconds % 3600) / 60);
    const secs = Math.floor(seconds % 60);
    return `${hrs.toString().padStart(2, '0')}:${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
}

document.getElementById('process-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const formData = new FormData(e.target);
    const loader = document.getElementById('loader');
    const resultsSection = document.getElementById('results-section');
    const submitBtn = document.getElementById('submit-btn');

    // UI Feedback
    loader.classList.remove('hidden');
    resultsSection.classList.add('hidden');
    submitBtn.disabled = true;

    try {
        const response = await fetch('/process', {
            method: 'POST',
            body: formData
        });

        const text = await response.text();
        let data;
        try {
            data = JSON.parse(text);
        } catch (e) {
            console.error("Failed to parse JSON:", text);
            alert("Server returned an invalid response. Check console for details.");
            return;
        }

        if (!response.ok) {
            alert("Error: " + (data.error || "Server error"));
            if (data.details) console.error(data.details);
            return;
        }

        if (data.status === 'success') {
            displayResults(data);
            resultsSection.classList.remove('hidden');
        } else {
            alert("Processing failed without a specific error.");
        }
    } catch (err) {
        console.error("Fetch error:", err);
        alert("A network or client-side error occurred. Check console for details.");
    } finally {
        loader.classList.add('hidden');
        submitBtn.disabled = false;
    }
});

function displayResults(data) {
    // 1. Display Timestamped Summaries
    const summaryList = document.getElementById('summary-list');
    summaryList.innerHTML = '';
    data.summaries.forEach(item => {
        const div = document.createElement('div');
        div.innerHTML = `<strong>[${formatTime(item.timestamp)}]</strong>: ${item.summary}`;
        summaryList.appendChild(div);
    });

    // 2. Display Structured Notes
    const updateList = (id, items) => {
        const list = document.getElementById(id);
        list.innerHTML = '';
        if (Array.isArray(items)) {
            items.forEach(text => {
                const li = document.createElement('li');
                li.textContent = text;
                list.appendChild(li);
            });
        }
    };

    updateList('list-definitions', data.structured.definitions);
    updateList('list-concepts', data.structured.key_concepts);
    updateList('list-examples', data.structured.examples);
    document.getElementById('text-conclusion').textContent = data.structured.conclusion;

    // 3. Display Quiz
    const quizContainer = document.getElementById('quiz-container');
    quizContainer.innerHTML = '';
    data.quiz.forEach((q, idx) => {
        const div = document.createElement('div');
        div.className = 'card quiz-item';
        div.style.marginBottom = '20px';
        
        let optionsHtml = q.options.map(opt => `
            <label style="display: block; margin: 5px 0;">
                <input type="radio" name="q${idx}" value="${opt}"> ${opt}
            </label>
        `).join('');

        div.innerHTML = `
            <p><strong>Q${idx + 1}:</strong> ${q.question}</p>
            ${optionsHtml}
            <button onclick="checkAnswer(this, '${q.answer}')" style="width: auto; margin-top: 10px;">Check Answer</button>
            <p class="feedback hidden"></p>
        `;
        quizContainer.appendChild(div);
    });
}

function checkAnswer(btn, correct) {
    const parent = btn.parentElement;
    const selected = parent.querySelector('input:checked');
    const feedback = parent.querySelector('.feedback');

    if (!selected) {
        alert("Please select an option!");
        return;
    }

    feedback.classList.remove('hidden');
    if (selected.value === correct) {
        feedback.textContent = "Correct! Well done.";
        feedback.style.color = "green";
    } else {
        feedback.textContent = `Incorrect. The correct answer is: ${correct}`;
        feedback.style.color = "red";
    }
}
