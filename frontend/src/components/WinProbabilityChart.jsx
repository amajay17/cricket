import React from "react";

import {
  ResponsiveContainer,
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
} from "recharts";

const WinProbabilityChart = ({ data }) => {

  console.log("CHART DATA:", data);

  // SAFE CHECK
  if (!Array.isArray(data)) {
    return (
      <div className="h-[400px] flex items-center justify-center text-slate-400">
        Invalid chart data
      </div>
    );
  }

  // REMOVE DUPLICATE OVERS
  const uniqueData = data.filter(
    (item, index, self) =>
      index === self.findIndex(
        (t) => t.over === item.over
      )
  );

  // SORT OVERS PROPERLY
  const cleanedData = uniqueData.sort(
    (a, b) => parseFloat(a.over) - parseFloat(b.over)
  );

  return (
    <ResponsiveContainer width="100%" height={400}>
      <LineChart data={cleanedData}>
        
        <CartesianGrid
          stroke="#1e293b"
          strokeDasharray="3 3"
        />

        <XAxis
          dataKey="over"
          stroke="#94a3b8"
        />

        <YAxis
          domain={[0, 100]}
          stroke="#94a3b8"
        />

        <Tooltip />

        <Line
          type="monotone"
          dataKey="probability"
          stroke="#22c55e"
          strokeWidth={3}
          dot={false}
        />

      </LineChart>
    </ResponsiveContainer>
  );
};

export default WinProbabilityChart;