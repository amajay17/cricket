import React from "react";

const MatchStats = ({ stats }) => {
  return (
    <div className="bg-slate-900 rounded-3xl p-6 border border-slate-800">

      <h2 className="text-2xl font-bold mb-6 text-cyan-400">
        Match Statistics
      </h2>

      <div className="grid grid-cols-2 gap-6">

        <div className="bg-slate-800 p-4 rounded-xl">
          <p className="text-slate-400">Current RR</p>
          <h1 className="text-3xl font-bold">
            {stats.current_rr}
          </h1>
        </div>

        <div className="bg-slate-800 p-4 rounded-xl">
          <p className="text-slate-400">Required RR</p>
          <h1 className="text-3xl font-bold">
            {stats.required_rr}
          </h1>
        </div>

        <div className="bg-slate-800 p-4 rounded-xl">
          <p className="text-slate-400">Target</p>
          <h1 className="text-3xl font-bold">
            {stats.target}
          </h1>
        </div>

        <div className="bg-slate-800 p-4 rounded-xl">
          <p className="text-slate-400">Projected Score</p>
          <h1 className="text-3xl font-bold">
            {stats.projected}
          </h1>
        </div>

      </div>

    </div>
  );
};

export default MatchStats;