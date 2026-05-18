import React from "react";

const MatchHeader = ({ match }) => {
  return (
    <div className="bg-slate-900 rounded-3xl p-6 border border-slate-800">
      
      <div className="flex justify-between items-center">
        
        <div>
          <h1 className="text-3xl font-bold">
            {match.team1} vs {match.team2}
          </h1>

          <p className="text-slate-400 mt-2">
            {match.venue}
          </p>
        </div>

        <div className="text-right">
          <h2 className="text-5xl font-bold text-cyan-400">
            {match.score}
          </h2>

          <p className="text-slate-400 mt-2">
            Overs: {match.overs}
          </p>
        </div>
      </div>
    </div>
  );
};

export default MatchHeader;