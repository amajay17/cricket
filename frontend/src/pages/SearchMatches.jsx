import { useState } from "react";

import API from "../services/api";

import MatchCard from "../components/MatchCard";

function SearchMatches() {

  const [query, setQuery] = useState("");

  const [matches, setMatches] = useState([]);

  const searchMatches = () => {

    API.get(`/search-matches?query=${query}`)
      .then((res) => {

        setMatches(res.data);
      })
      .catch((err) => {

        console.log(err);
      });
  };

  return (

    <div className="p-6">

      <h1 className="text-4xl font-bold text-cyan-400 mb-6">
        Search Matches
      </h1>

      <div className="flex gap-4 mb-6">

        <input
          type="text"
          placeholder="Search teams..."
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          className="bg-slate-900 border border-slate-700 px-4 py-3 rounded-xl w-full"
        />

        <button
          onClick={searchMatches}
          className="bg-cyan-500 px-6 rounded-xl font-semibold"
        >
          Search
        </button>

      </div>

      <div className="grid md:grid-cols-2 xl:grid-cols-3 gap-6">

        {matches.map((match) => (

          <MatchCard
            key={match._id}
            match={match}
          />

        ))}

      </div>

    </div>
  );
}

export default SearchMatches;