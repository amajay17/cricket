import { Routes, Route } from "react-router-dom";

import Dashboard from "./pages/Dashboard";
import MatchDetails from "./pages/MatchDetails";
import RecentMatches from "./pages/RecentMatches";
import SearchMatches from "./pages/SearchMatches";

function App() {
  return (
    <Routes>
      <Route path="/" element={<Dashboard />} />

      <Route path="/recent-matches" element={<RecentMatches />} />

      <Route path="/search-matches" element={<SearchMatches />} />

      <Route path="/match/:id" element={<MatchDetails />} />
    </Routes>
  );
}

export default App;