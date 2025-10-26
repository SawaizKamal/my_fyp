import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import LandingPage from './pages/LandingPage';
import SearchPage from './pages/SearchPage';
import ProcessPage from './pages/ProcessPage';
import ResultPage from './pages/ResultPage';

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<LandingPage />} />
        <Route path="/search" element={<SearchPage />} />
        <Route path="/process/:videoId" element={<ProcessPage />} />
        <Route path="/result/:taskId" element={<ResultPage />} />
      </Routes>
    </Router>
  );
}

export default App;
