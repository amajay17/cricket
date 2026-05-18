import React from "react";

const AIInsights = ({ insights }) => {
  return (
    <div className="bg-slate-900 p-6 rounded-3xl border border-slate-800">

      <h2 className="text-xl font-bold mb-6 text-cyan-400">
        AI Match Insights
      </h2>

      <div className="space-y-4">

        {Array.isArray(insights) && insights.map((item, index) => (

          <div
            key={index}
            className="bg-slate-800 p-4 rounded-xl"
          >
            {item}
          </div>

        ))}

      </div>

    </div>
  );
};

export default AIInsights;