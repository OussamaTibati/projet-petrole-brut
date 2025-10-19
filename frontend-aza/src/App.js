import React, { useState, useEffect, useRef } from 'react';
import { Line } from 'react-chartjs-2';
import { Chart as ChartJS, CategoryScale, LinearScale, PointElement, LineElement, Title, Tooltip, Legend, Filler } from 'chart.js';
import './App.css';
import logoAza from './Aza-Petrosolutions-Logo_JPG.png'; // Assurez-vous que le logo est bien là
import logocamion from './pomps.webp';


// Enregistrer les composants Chart.js (ne change pas)
ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, Title, Tooltip, Legend, Filler);

// --- Composants des Pages ---

const Header = ({ setPage }) => (
  <header className="app-header">
    <img src={logoAza} alt="Logo AZA PETROSOLUTIONS" className="logo" />
    <nav className="main-nav">
      <a href="#accueil" onClick={(e) => { e.preventDefault(); setPage('accueil'); }}>Accueil</a>
      <a href="#outils" onClick={(e) => { e.preventDefault(); setPage('chatbot'); }}>Outils d'Analyse</a>
    </nav>
    <a href="https://aza.ma/contact/" target="_blank" rel="noopener noreferrer" className="contact-button">Contactez-Nous</a>
  </header>
 );

const HeroSection = ({ setPage }) => (
  <section className="hero-section">
    <div className="hero-content">
      <h1>Nos solutions répondant à tous vos besoins.</h1>
      <p>
        Pour simplifier et automatiser tous les processus associés à la distribution de carburant,
        notre expertise de l'analyse et du traitement des données appliqué pour vos problématiques.
      </p>
      <div className="hero-buttons">
        <a href="#outils" className="btn btn-primary" onClick={(e) => { e.preventDefault(); setPage('chatbot'); }}>Découvrir Nos Outils</a>
        <a href="https://aza.ma/a-propos/" target="_blank" rel="noopener noreferrer" className="btn btn-secondary">En Savoir Plus →</a>
      </div>
    </div>
    <div className="hero-image">
      {/* On utilise l'image depuis le dossier public */}
      <img src={logocamion}alt="Camion citerne et pompes à essence" />
    </div>
  </section>
 );

const ChatbotPage = () => {
    // Le code du composant Chatbot que nous avions avant
    const [messages, setMessages] = useState([{ text: 'Bonjour ! Je suis l\'assistant d\'AZA PETROSOLUTIONS. Posez-moi une question.', sender: 'bot' }]);
    const [input, setInput] = useState('');
    const chatWindowRef = useRef(null);

    useEffect(() => { if (chatWindowRef.current) { chatWindowRef.current.scrollTop = chatWindowRef.current.scrollHeight; }}, [messages]);

    const handleSend = async (e) => {
        e.preventDefault();
        if (!input.trim()) return;
        const userMessage = { text: input, sender: 'user' };
        setMessages(prev => [...prev, userMessage]);
        setInput('');
        try {
            const response = await fetch('http://localhost:5000/ask', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ question: input } ) });
            if (!response.ok) throw new Error('Erreur réseau');
            const data = await response.json();
            setMessages(prev => [...prev, { text: data.reponse, sender: 'bot' }]);
        } catch (error) {
            setMessages(prev => [...prev, { text: 'Désolé, une erreur de communication est survenue.', sender: 'bot' }]);
        }
    };

    return (
        <div className="tool-page">
            <h2>Assistant d'Analyse par Chat</h2>
            <div className="tool-container">
                <div className="chat-window" ref={chatWindowRef}>
                    {messages.map((msg, index) => (
                        <div key={index} className={`message ${msg.sender === 'user' ? 'user-message' : 'bot-message'}`}>{msg.text}</div>
                    ))}
                </div>
                <form onSubmit={handleSend} className="chat-form">
                    <input type="text" value={input} onChange={(e) => setInput(e.target.value)} placeholder="Posez votre question sur les prix..." />
                    <button type="submit">Envoyer</button>
                </form>
            </div>
        </div>
    );
};

const PredictionPage = () => {
    // Le code du composant Prediction que nous avions avant
    const [chartData, setChartData] = useState(null);
    const [loading, setLoading] = useState(false);

    const fetchPrediction = async () => {
        setLoading(true); setChartData(null);
        try {
            const response = await fetch('http://localhost:5001/predict' );
            if (!response.ok) throw new Error('Erreur réseau');
            const data = await response.json();
            setChartData({
                labels: data.map(item => item.ds),
                datasets: [{ label: 'Prédiction', data: data.map(item => item.yhat), borderColor: '#e4002b', backgroundColor: 'rgba(228, 0, 43, 0.2)', tension: 0.1, fill: true }]
            });
        } catch (error) { alert('Impossible de charger les données de prédiction.'); } 
        finally { setLoading(false); }
    };
    
    const chartOptions = { responsive: true, plugins: { legend: { display: false }, title: { display: true, text: 'Prédiction du Prix du Pétrole à 90 Jours', color: '#333', font: { size: 16 } } }, scales: { x: { title: { display: true, text: 'Date' } }, y: { title: { display: true, text: 'Prix (USD)' } } } };

    return (
        <div className="tool-page" style={{ paddingTop: 0 }}>
            <h2>Outil de Prédiction des Prix</h2>
            <div className="tool-container">
                <div className="prediction-controls">
                    <button onClick={fetchPrediction} disabled={loading}>{loading ? 'Chargement...' : 'Lancer la Prédiction à 90 jours'}</button>
                </div>
                <div className="chart-container">
                    {chartData && <Line data={chartData} options={chartOptions} />}
                </div>
            </div>
        </div>
    );
};


// --- Composant Principal de l'Application ---
function App() {
  const [page, setPage] = useState('accueil'); // 'accueil', 'chatbot', 'prediction'

  const renderPage = () => {
    switch (page) {
      case 'chatbot':
        return <ChatbotPage />;
      case 'prediction':
        return <PredictionPage />;
      case 'accueil':
      default:
        return <HeroSection setPage={setPage} />;
    }
  };
  
  // Petite astuce pour combiner les deux outils sur une seule "page"
  const renderToolPage = () => (
    <>
      <ChatbotPage />
      <PredictionPage />
    </>
  );

  return (
    <div className="App">
      <Header setPage={setPage} />
      <main>
        {page === 'accueil' ? <HeroSection setPage={setPage} /> : renderToolPage()}
      </main>
    </div>
  );
}

export default App;
