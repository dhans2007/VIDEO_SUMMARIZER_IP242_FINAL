document.addEventListener('DOMContentLoaded', () => {
    // DOM Elements
    const tabs = document.querySelectorAll('.tab-btn');
    const tabContents = document.querySelectorAll('.tab-content');
    const dropZone = document.getElementById('drop-zone');
    const fileInput = document.getElementById('video-file');
    const fileNameDisplay = document.getElementById('file-name');
    const processBtn = document.getElementById('process-btn');
    const loadingSection = document.getElementById('loading-section');
    const resultsSection = document.getElementById('results-section');
    const resultTabs = document.querySelectorAll('.result-tab-btn');
    const resultContents = document.querySelectorAll('.result-content');

    // Tab Switching (Input)
    tabs.forEach(tab => {
        tab.addEventListener('click', () => {
            tabs.forEach(t => t.classList.remove('active'));
            tabContents.forEach(c => c.classList.remove('active'));
            
            tab.classList.add('active');
            const target = document.getElementById(`${tab.dataset.tab}-tab`);
            target.classList.add('active');
        });
    });

    // File Upload Handling
    dropZone.addEventListener('click', () => fileInput.click());

    dropZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        dropZone.classList.add('dragover');
    });

    dropZone.addEventListener('dragleave', () => {
        dropZone.classList.remove('dragover');
    });

    dropZone.addEventListener('drop', (e) => {
        e.preventDefault();
        dropZone.classList.remove('dragover');
        if (e.dataTransfer.files.length) {
            handleFile(e.dataTransfer.files[0]);
        }
    });

    fileInput.addEventListener('change', (e) => {
        if (e.target.files.length) {
            handleFile(e.target.files[0]);
        }
    });

    function handleFile(file) {
        if (file.type.startsWith('video/')) {
            fileNameDisplay.textContent = `Selected: ${file.name}`;
            // Reset URL input if file is selected
            document.getElementById('video-url').value = '';
        } else {
            alert('Please upload a valid video file (.mp4, .mov)');
        }
    }

    // Process Button Logic
    processBtn.addEventListener('click', async () => {
        const activeTab = document.querySelector('.tab-btn.active').dataset.tab;
        const formData = new FormData();

        if (activeTab === 'upload') {
            const file = fileInput.files[0];
            if (!file) {
                alert('Please select a video file first.');
                return;
            }
            formData.append('video', file);
        } else {
            const url = document.getElementById('video-url').value;
            if (!url) {
                alert('Please enter a video URL.');
                return;
            }
            // Prepare JSON for URL
            // payload = JSON.stringify({ url: url }); 
            alert("URL processing is currently under development. Please upload a file.");
            return;
        }

        // UI State: Loading
        processBtn.disabled = true;
        loadingSection.classList.remove('hidden');
        resultsSection.classList.add('hidden');
        document.getElementById('loading-text').textContent = "Uploading and processing... This may take a while.";

        try {
            const response = await fetch('http://localhost:5000/api/process', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();

            if (!response.ok) throw new Error(data.error || 'Processing failed');

            // Update UI with results
            const summaryContent = document.getElementById('summary-content');
            // Format text with line breaks and handle empty results
            const formattedSummary = data.summary ? data.summary.replace(/\n/g, '<br>') : 'No transcript generated.';
            summaryContent.innerHTML = `<p>${formattedSummary}</p>`;
            
            // Render Quiz
            const quizContent = document.getElementById('quiz-content');
            if (data.quiz && data.quiz.length > 0) {
                let quizHTML = '<div class="quiz-container">';
                data.quiz.forEach((q, index) => {
                    quizHTML += `
                        <div class="quiz-item">
                            <p class="question"><strong>Q${index + 1}:</strong> ${q.question}</p>
                            <div class="options">
                                ${q.options.map(opt => `<button class="option-btn" onclick="this.style.backgroundColor = '${opt === q.answer ? '#d4edda' : '#f8d7da'}'">${opt}</button>`).join('')}
                            </div>
                            <p class="answer hidden">Correct Answer: ${q.answer}</p>
                        </div>
                    `;
                });
                quizHTML += '</div>';
                quizContent.innerHTML = quizHTML;
            } else {
                quizContent.innerHTML = '<p>Video too short to generate a quiz.</p>';
            }

            // Force Summary tab to be active to ensure visibility
            document.querySelectorAll('.result-tab-btn').forEach(b => b.classList.remove('active'));
            document.querySelectorAll('.result-content').forEach(c => c.classList.remove('active'));
            document.querySelector('.result-tab-btn[data-result="summary"]').classList.add('active');
            summaryContent.classList.add('active');
            
            loadingSection.classList.add('hidden');
            resultsSection.classList.remove('hidden');
        } catch (error) {
            alert(`Error: ${error.message}`);
            loadingSection.classList.add('hidden');
        } finally {
            processBtn.disabled = false;
        }
    });

    // Result Tabs Switching
    resultTabs.forEach(tab => {
        tab.addEventListener('click', () => {
            resultTabs.forEach(t => t.classList.remove('active'));
            resultContents.forEach(c => c.classList.remove('active'));
            
            tab.classList.add('active');
            const target = document.getElementById(`${tab.dataset.result}-content`);
            target.classList.add('active');
        });
    });
});