import { useEffect, useState } from "react";

import { useParams } from "react-router-dom";

import API from "../services/api";

function MatchDetails() {

  const { id } = useParams();

  const [match, setMatch] = useState(null);

  useEffect(() => {

    API.get(`/match/${id}`)
      .then((res) => {

        setMatch(res.data);
      })
      .catch((err) => {

        console.log(err);
      });

  }, [id]);

  if (!match) {
    return <div className="p-6">Loading...</div>;
  }

  return (

    <div className="p-6 text-white">

      <h1 className="text-5xl font-bold mb-6">
        {match.team1} vs {match.team2}
      </h1>

      <div className="grid md:grid-cols-2 gap-6">

        <div className="bg-slate-900 p-6 rounded-2xl">

          <h2 className="text-2xl font-bold mb-4">
            Match Info
          </h2>

          <p>Venue: {match.venue}</p>

          <p>Date: {match.date}</p>

          <p>Winner: {match.winner}</p>

          <p>Result: {match.result}</p>

        </div>

        <div className="bg-slate-900 p-6 rounded-2xl">

          <h2 className="text-2xl font-bold mb-4">
            Scores
          </h2>

          <p>{match.team1}: {match.team1_score}/{match.team1_wickets}</p>

          <p>{match.team2}: {match.team2_score}/{match.team2_wickets}</p>

        </div>

      </div>

    </div>
  );
}

export default MatchDetails;