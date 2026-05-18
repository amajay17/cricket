import { useEffect, useState } from "react";
import axios from "axios";
import Navbar from "../components/Navbar";
import { useNavigate } from "react-router-dom";

function RecentMatches() {

  const [matches, setMatches] = useState([]);

  const navigate = useNavigate();

  useEffect(() => {

    axios
      .get("http://127.0.0.1:8000/recent-matches")

      .then((res) => {
        setMatches(res.data);
      })

      .catch((err) => {
        console.log(err);
      });

  }, []);

  return (

    <div className="min-h-screen bg-[#020617] text-white">

      <Navbar />

      {/* HERO SECTION */}
      <div className="px-8 pt-10 pb-4">

        <h1 className="text-5xl font-black text-cyan-400">
          Recent Matches
        </h1>

        <p className="text-slate-400 mt-3 text-lg">
          Historical match analytics and completed match insights
        </p>

      </div>

      {/* MATCH LIST */}
      <div className="px-8 pb-10 grid gap-8">

        {matches.map((item, index) => (

          <div
            key={index}
            onClick={() => navigate("/")}

            className="
              bg-white/5
              backdrop-blur-lg
              border border-cyan-500/10
              rounded-3xl
              p-8
              hover:border-cyan-400
              hover:scale-[1.01]
              hover:shadow-cyan-500/20
              hover:shadow-2xl
              transition-all
              duration-300
              cursor-pointer
            "
          >

            <div className="flex justify-between items-center">

              {/* LEFT */}
              <div>

                <h2 className="text-4xl font-bold">

                  {item.team1}

                  <span className="text-cyan-400 mx-3">
                    vs
                  </span>

                  {item.team2}

                </h2>

                <p className="text-slate-400 mt-4 text-lg">
                  {item.venue}
                </p>

                <div className="flex gap-4 mt-4">

                  <div className="bg-cyan-500/20 text-cyan-400 px-4 py-2 rounded-xl text-sm">
                    {item.match_type}
                  </div>

                  <div className="bg-pink-500/20 text-pink-400 px-4 py-2 rounded-xl text-sm">
                    {item.date}
                  </div>

                </div>

              </div>

              {/* RIGHT */}
              <div className="text-right">

                <p className="text-4xl font-black text-cyan-400">
                  {item.team1_score}/{item.team1_wickets}
                </p>

                <p className="text-4xl font-black text-pink-400 mt-3">
                  {item.team2_score}/{item.team2_wickets}
                </p>

                <div className="mt-5 inline-block bg-green-500/20 text-green-400 px-5 py-2 rounded-2xl font-bold">
                  Winner: {item.winner}
                </div>

              </div>

            </div>

          </div>

        ))}

      </div>

    </div>
  );
}

export default RecentMatches;