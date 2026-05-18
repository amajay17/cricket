import React from "react";

const BattersTable = ({ batters }) => {
  return (
    <div className="bg-slate-900 rounded-3xl p-6 border border-slate-800">

      <h2 className="text-2xl font-bold mb-6 text-cyan-400">
        Batters
      </h2>

      <div className="overflow-x-auto">

        <table className="w-full">

          <thead>
            <tr className="text-slate-400 border-b border-slate-700">

              <th className="text-left pb-4">Player</th>
              <th>R</th>
              <th>B</th>
              <th>SR</th>
              <th>4s</th>
              <th>6s</th>

            </tr>
          </thead>

          <tbody>

            {Array.isArray(batters) && batters.map((player, index) => (

              <tr
                key={index}
                className="border-b border-slate-800"
              >

                <td className="py-4 font-semibold">
                  {player.name}
                </td>

                <td className="text-center">{player.runs}</td>
                <td className="text-center">{player.balls}</td>
                <td className="text-center">{player.sr}</td>
                <td className="text-center">{player.fours}</td>
                <td className="text-center">{player.sixes}</td>

              </tr>

            ))}

          </tbody>

        </table>

      </div>

    </div>
  );
};

export default BattersTable;