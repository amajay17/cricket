import { Link } from "react-router-dom";

function MatchCard({ match }) {

  return (

    <Link to={`/match/${match._id}`}>

      <div className="bg-slate-900 border border-slate-800 rounded-2xl p-5 hover:border-cyan-500 transition-all">

        <h2 className="text-2xl font-bold text-white mb-3">
          {match.team1} vs {match.team2}
        </h2>

        <p className="text-slate-400">
          {match.venue}
        </p>

        <p className="mt-3 text-green-400">
          Winner: {match.winner}
        </p>

        <p className="text-slate-300">
          {match.result}
        </p>

      </div>

    </Link>
  );
}

export default MatchCard;