import React from "react";

const BowlersTable = ({ bowlers }) => {
  return (
    <div className="bg-slate-900 rounded-3xl p-6 border border-slate-800">

      <h2 className="text-2xl font-bold mb-6 text-cyan-400">
        Bowlers
      </h2>

      <div className="overflow-x-auto">

        <table className="w-full">

          <thead>
            <tr className="text-slate-400 border-b border-slate-700">

              <th className="text-left pb-4">Bowler</th>
              <th>O</th>
              <th>R</th>
              <th>W</th>
              <th>ECO</th>

            </tr>
          </thead>

          <tbody>

            {Array.isArray(bowlers) && bowlers.map((player, index) => (

              <tr
                key={index}
                className="border-b border-slate-800"
              >

                <td className="py-4 font-semibold">
                  {player.name}
                </td>

                <td className="text-center">{player.overs}</td>
                <td className="text-center">{player.runs}</td>
                <td className="text-center">{player.wickets}</td>
                <td className="text-center">{player.economy}</td>

              </tr>

            ))}

          </tbody>

        </table>

      </div>

    </div>
  );
};

export default BowlersTable;