import React from "react";
import { CircularProgressbar } from "react-circular-progressbar";
import "react-circular-progressbar/dist/styles.css";

const WinGauge = ({ probability }) => {
  return (
    <div className="bg-slate-900 p-6 rounded-3xl border border-slate-800">
      
      <h2 className="text-xl font-bold mb-6">
        Win Probability
      </h2>

      <div className="w-52 mx-auto">
        <CircularProgressbar
          value={probability}
          text={`${probability}%`}
        />
      </div>

      <div className="text-center mt-6">
        <p className="text-green-400 font-bold text-xl">
          FAVOUR
        </p>
      </div>
    </div>
  );
};

export default WinGauge;