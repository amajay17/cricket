import logo from "../assets/logo.png";
import { Link } from "react-router-dom";

const Navbar = () => {
  return (
    <div className="w-full h-20 bg-slate-900 border-b border-slate-800 px-8 flex items-center justify-between">

      {/* LEFT SIDE */}
      <div className="flex items-center gap-4">

        <img
          src={logo}
          alt="logo"
          className="w-12 h-12 rounded-xl"
        />

        <div>
          <h1 className="text-2xl font-bold text-cyan-400">
            CricketWinPredict360
          </h1>

        </div>
      </div>

      {/* NAVIGATION */}
      <div className="flex items-center gap-6 text-white font-medium">

        <Link
            to="/"
              className="px-4 py-2 rounded-xl hover:bg-cyan-500/20"
          >
                Dashboard
        </Link>

        <Link
          to="/recent-matches"
          className="px-4 py-2 rounded-xl hover:bg-cyan-500/20"
        >
          Recent Matches
        </Link>

        <Link
          to="/search-matches"
          className="px-4 py-2 rounded-xl hover:bg-cyan-500/20"
        >
          Search
        </Link>
      </div>

      {/* STATUS */}
      <div className="bg-green-500/20 px-4 py-2 rounded-xl text-green-400 font-semibold">
        ● Live System Active
      </div>

    </div>
  );
};

export default Navbar;