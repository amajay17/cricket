import React, { useEffect, useState } from "react";

import Navbar from "../components/Navbar";
import MatchHeader from "../components/MatchHeader";
import WinGauge from "../components/WinGauge";
import AIInsights from "../components/AIInsights";
import BattersTable from "../components/BattersTable";
import BowlersTable from "../components/BowlersTable";
import MatchStats from "../components/MatchStats";
import WinProbabilityChart from "../components/WinProbabilityChart";

import API from "../services/api";

const Dashboard = () => {

  const [data, setData] = useState(null);

  const [loading, setLoading] = useState(true);

  const [error, setError] = useState("");

  // -----------------------------------
  // FETCH LIVE MATCH
  // -----------------------------------

  const fetchMatch = async () => {

    try {

      setError("");

      const response = await API.get("/live-match");

      console.log("LIVE MATCH DATA:", response.data);

      setData(response.data);

    } catch (err) {

      console.log(err);

      setError("Failed to load live match");

    } finally {

      setLoading(false);

    }

  };

  // -----------------------------------
  // AUTO REFRESH
  // -----------------------------------

  useEffect(() => {

    fetchMatch();

    const interval = setInterval(() => {

      fetchMatch();

    }, 10000);

    return () => clearInterval(interval);

  }, []);

  // -----------------------------------
  // LOADING SCREEN
  // -----------------------------------

  if (loading) {

    return (

      <div className="min-h-screen bg-slate-950 flex items-center justify-center">

        <h1 className="text-white text-2xl">
          Loading Live Match...
        </h1>

      </div>

    );

  }

  // -----------------------------------
  // ERROR SCREEN
  // -----------------------------------

  if (error) {

    return (

      <div className="min-h-screen bg-slate-950 flex items-center justify-center">

        <div className="text-center">

          <h1 className="text-red-500 text-3xl font-bold mb-4">
            API Error
          </h1>

          <p className="text-white">
            {error}
          </p>

        </div>

      </div>

    );

  }

  // -----------------------------------
  // SAFE DATA
  // -----------------------------------

  const match = data?.match || {};

  const batters = data?.batters || [];

  const bowlers = data?.bowlers || [];

  const stats = data?.stats || {};

  const insights = data?.insights || [];

  // IMPORTANT FIX
  const winProbabilityData = Array.isArray(data?.history)
    ? data.history
    : [];

  const currentProbability =
    data?.current_probability || 0;

  // -----------------------------------
  // MAIN UI
  // -----------------------------------

  return (

    <div className="min-h-screen bg-slate-950">

      <Navbar />

      <div className="p-8 space-y-8">

        {/* MATCH HEADER */}

        <MatchHeader
          match={{
            team1: match.team1 || "Team A",
            team2: match.team2 || "Team B",
            venue: match.venue || "Unknown Venue",
            score: match.score || "0/0",
            overs: match.overs || "0"
          }}
        />

        {/* WIN PROBABILITY + CHART */}

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">

          {/* WIN GAUGE */}

          <WinGauge
            probability={currentProbability}
          />

          {/* CHART */}

          <div className="lg:col-span-2 bg-slate-900 rounded-2xl p-6">

            <div className="flex items-center justify-between mb-6">

              <div>

                <h2 className="text-white text-3xl font-bold">
                  Ball-by-Ball Win Probability
                </h2>

                <p className="text-slate-400 mt-1">
                  Live match prediction movement
                </p>

              </div>

              <div className="bg-green-500/20 text-green-400 px-4 py-2 rounded-xl text-sm font-semibold">
                AI Prediction
              </div>

            </div>

            {/* SAFE CHART */}

            {winProbabilityData.length > 0 ? (

              <WinProbabilityChart
                data={winProbabilityData}
              />

            ) : (

              <div className="h-[400px] flex items-center justify-center text-slate-400">
                No prediction history available
              </div>

            )}

          </div>

        </div>

        {/* BATTERS + BOWLERS */}

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">

          <BattersTable
            batters={batters}
          />

          <BowlersTable
            bowlers={bowlers}
          />

        </div>

        {/* MATCH STATS + AI INSIGHTS */}

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">

          <MatchStats
            stats={{
              current_rr: stats.current_rr || 0,
              required_rr: stats.required_rr || 0,
              target: stats.target || 0,
            }}
          />

          <AIInsights
            insights={insights}
          />

        </div>

      </div>

    </div>

  );

};

export default Dashboard;