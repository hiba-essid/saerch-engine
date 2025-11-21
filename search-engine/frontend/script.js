// Configuration
const API_BASE_URL = 'http://localhost:8000';

// État de l'application
let currentMode = 'search';

// Éléments DOM
const searchInput = document.getElementById('search-input');
const searchBtn = document.getElementById('search-btn');
const nResults = document.getElementById('n-results');
const resultsDiv = document.getElementById('results');
const loadingDiv = document.getElementById('loading');
const docCount = document.getElementById('doc-count');
const fileInput = document.getElementById('file-input');
const uploadArea = document.getElementById('upload-area');
const uploadStatus = document.getElementById('upload-status');
const textInput = document.getElementById('text-input');
const addTextBtn = document.getElementById('add-text-btn');
const clearBtn = document.getElementById('clear-btn');
const tabs = document.querySelectorAll('.tab');

// Initialisation
document.addEventListener('DOMContentLoaded', () => {
    loadStats();
    setupEventListeners();
});

// Configuration des écouteurs d'événements
function setupEventListeners() {
    // Recherche
    searchBtn.addEventListener('click', handleSearch);
    searchInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') handleSearch();
    });

    // Tabs
    tabs.forEach(tab => {
        tab.addEventListener('click', () => {
            tabs.forEach(t => t.classList.remove('active'));
            tab.classList.add('active');
            currentMode = tab.dataset.mode;
            updatePlaceholder();
        });
    });

    // Upload
    uploadArea.addEventListener('click', () => fileInput.click());
    uploadArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadArea.style.borderColor = 'var(--primary-color)';
    });
    uploadArea.addEventListener('dragleave', () => {
        uploadArea.style.borderColor = 'var(--border-color)';
    });
    uploadArea.addEventListener('drop', handleFileDrop);
    fileInput.addEventListener('change', handleFileSelect);

    // Text input
    addTextBtn.addEventListener('click', handleAddText);

    // Clear
    clearBtn.addEventListener('click', handleClear);
}

// Mise à jour du placeholder
function updatePlaceholder() {
    const placeholders = {
        search: 'Recherchez dans vos documents...',
        summary: 'Entrez une requête pour générer un résumé...',
        question: 'Posez votre question...'
    };
    searchInput.placeholder = placeholders[currentMode] || placeholders.search;
}

// Recherche
async function handleSearch() {
    const query = searchInput.value.trim();
    if (!query) {
        showError('Veuillez entrer une requête');
        return;
    }

    showLoading();
    resultsDiv.innerHTML = '';

    try {
        let endpoint, data;
        const n = parseInt(nResults.value);

        switch (currentMode) {
            case 'search':
                endpoint = '/search';
                data = await apiPost(endpoint, { query, n_results: n });
                displaySearchResults(data);
                break;
            case 'summary':
                endpoint = '/summary';
                data = await apiPost(endpoint, { query, n_results: n });
                displaySummary(data);
                break;
            case 'question':
                endpoint = '/question';
                data = await apiPost(endpoint, { question: query, n_results: n });
                displayAnswer(data);
                break;
        }
    } catch (error) {
        showError(error.message);
    } finally {
        hideLoading();
    }
}

// Affichage des résultats de recherche
function displaySearchResults(data) {
    if (!data.results || data.results.length === 0) {
        resultsDiv.innerHTML = '<p style="text-align: center; color: var(--text-secondary);">Aucun résultat trouvé</p>';
        return;
    }

    resultsDiv.innerHTML = `
        <div style="margin-bottom: 20px; color: var(--text-secondary);">
            ${data.total_results} résultat(s) trouvé(s) pour "${data.query}"
        </div>
    `;

    data.results.forEach(result => {
        const card = document.createElement('div');
        card.className = 'result-card';
        
        const metadata = result.metadata || {};
        const metadataHTML = Object.keys(metadata).length > 0 ? `
            <div class="result-metadata">
                ${Object.entries(metadata)
                    .filter(([key]) => !key.startsWith('_'))
                    .map(([key, value]) => `
                        <span class="metadata-tag">${key}: ${value}</span>
                    `).join('')}
            </div>
        ` : '';

        card.innerHTML = `
            <div class="result-header">
                <span class="result-rank">#${result.rank}</span>
                <span class="result-score">${(result.relevance_score * 100).toFixed(1)}% pertinent</span>
            </div>
            <div class="result-text">${escapeHtml(result.text)}</div>
            ${metadataHTML}
        `;
        
        resultsDiv.appendChild(card);
    });
}

// Affichage du résumé
function displaySummary(data) {
    const card = document.createElement('div');
    card.className = 'summary-card';
    
    card.innerHTML = `
        <div class="summary-header">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
            </svg>
            <h3>Résumé Contextuel</h3>
        </div>
        <div class="summary-text">${escapeHtml(data.summary)}</div>
    `;
    
    resultsDiv.appendChild(card);

    // Afficher les sources détaillées
    if (data.sources && data.sources.length > 0) {
        const sourcesTitle = document.createElement('h4');
        sourcesTitle.textContent = 'Sources détaillées:';
        sourcesTitle.style.marginTop = '30px';
        sourcesTitle.style.marginBottom = '15px';
        resultsDiv.appendChild(sourcesTitle);

        data.sources.forEach(source => {
            const sourceCard = document.createElement('div');
            sourceCard.className = 'result-card';
            
            sourceCard.innerHTML = `
                <div class="result-header">
                    <span class="result-rank">#${source.rank}</span>
                    <span class="result-score">${(source.relevance * 100).toFixed(1)}% pertinent</span>
                </div>
                <div class="result-text">${escapeHtml(source.text)}</div>
            `;
            
            resultsDiv.appendChild(sourceCard);
        });
    }
}

// Affichage de la réponse
function displayAnswer(data) {
    const confidenceClass = 
        data.confidence > 0.7 ? 'confidence-high' :
        data.confidence > 0.5 ? 'confidence-medium' : 'confidence-low';
    
    const confidenceText = 
        data.confidence > 0.7 ? 'Haute' :
        data.confidence > 0.5 ? 'Moyenne' : 'Faible';

    const card = document.createElement('div');
    card.className = 'answer-card';
    
    card.innerHTML = `
        <div class="answer-header">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
            <h3>Réponse</h3>
            <span class="confidence-badge ${confidenceClass}">
                Confiance: ${confidenceText} (${(data.confidence * 100).toFixed(0)}%)
            </span>
        </div>
        <div class="answer-text">${escapeHtml(data.answer)}</div>
    `;
    
    resultsDiv.appendChild(card);

    // Afficher les sources
    if (data.sources && data.sources.length > 0) {
        const sourcesTitle = document.createElement('h4');
        sourcesTitle.textContent = 'Sources utilisées:';
        sourcesTitle.style.marginTop = '30px';
        sourcesTitle.style.marginBottom = '15px';
        resultsDiv.appendChild(sourcesTitle);

        data.sources.forEach((source, index) => {
            const sourceCard = document.createElement('div');
            sourceCard.className = 'result-card';
            
            sourceCard.innerHTML = `
                <div class="result-header">
                    <span class="result-rank">#${index + 1}</span>
                    <span class="result-score">${(source.relevance * 100).toFixed(1)}% pertinent</span>
                </div>
                <div class="result-text">${escapeHtml(source.text.substring(0, 300))}...</div>
            `;
            
            resultsDiv.appendChild(sourceCard);
        });
    }
}

// Gestion de l'upload de fichier
function handleFileDrop(e) {
    e.preventDefault();
    uploadArea.style.borderColor = 'var(--border-color)';
    
    const files = e.dataTransfer.files;
    if (files.length > 0) {
        uploadFile(files[0]);
    }
}

function handleFileSelect(e) {
    const files = e.target.files;
    if (files.length > 0) {
        uploadFile(files[0]);
    }
}

async function uploadFile(file) {
    const formData = new FormData();
    formData.append('file', file);

    uploadStatus.textContent = `Upload de ${file.name}...`;
    uploadStatus.className = 'upload-status';

    try {
        const response = await fetch(`${API_BASE_URL}/upload`, {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (data.success) {
            uploadStatus.textContent = `✓ ${data.message} (${data.chunks_created} chunks créés)`;
            uploadStatus.className = 'upload-status success';
            loadStats();
        } else {
            throw new Error(data.detail || 'Erreur lors de l\'upload');
        }
    } catch (error) {
        uploadStatus.textContent = `✗ ${error.message}`;
        uploadStatus.className = 'upload-status error';
    }

    fileInput.value = '';
}

// Ajout de texte
async function handleAddText() {
    const text = textInput.value.trim();
    if (!text) {
        alert('Veuillez entrer du texte');
        return;
    }

    addTextBtn.disabled = true;
    addTextBtn.textContent = 'Indexation...';

    try {
        console.log('Envoi du texte:', text.substring(0, 100));
        const data = await apiPost('/add-text', { text });
        console.log('Réponse reçue:', data);
        
        if (data.success) {
            alert(`✓ Texte indexé avec succès!\n\n- ${data.chunks_created} chunk(s) créé(s)\n- ${data.total_characters} caractères`);
            textInput.value = '';
            loadStats();
        } else {
            throw new Error('La réponse indique un échec');
        }
    } catch (error) {
        console.error('Erreur complète:', error);
        alert(`❌ Erreur lors de l'indexation:\n\n${error.message}\n\nVérifiez que le serveur backend est bien démarré sur http://localhost:8000`);
    } finally {
        addTextBtn.disabled = false;
        addTextBtn.innerHTML = `
            <svg class="btn-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
            </svg>
            Indexer le texte
        `;
    }
}

// Vider la base
async function handleClear() {
    if (!confirm('Êtes-vous sûr de vouloir vider toute la base de données ?')) {
        return;
    }

    try {
        const response = await fetch(`${API_BASE_URL}/clear`, { method: 'DELETE' });
        const data = await response.json();
        
        if (data.success) {
            alert('✓ Base de données vidée');
            resultsDiv.innerHTML = '';
            loadStats();
        }
    } catch (error) {
        alert(`Erreur: ${error.message}`);
    }
}

// Chargement des statistiques
async function loadStats() {
    try {
        const data = await apiGet('/stats');
        docCount.textContent = data.total_documents;
    } catch (error) {
        console.error('Erreur lors du chargement des stats:', error);
    }
}

// Fonctions utilitaires API
async function apiGet(endpoint) {
    const response = await fetch(`${API_BASE_URL}${endpoint}`);
    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || 'Erreur API');
    }
    return response.json();
}

async function apiPost(endpoint, data) {
    const response = await fetch(`${API_BASE_URL}${endpoint}`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
    });
    
    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || 'Erreur API');
    }
    
    return response.json();
}

// Fonctions UI
function showLoading() {
    loadingDiv.style.display = 'block';
}

function hideLoading() {
    loadingDiv.style.display = 'none';
}

function showError(message) {
    resultsDiv.innerHTML = `
        <div style="padding: 20px; background: #fee2e2; color: #991b1b; border-radius: 8px;">
            <strong>Erreur:</strong> ${escapeHtml(message)}
        </div>
    `;
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}
