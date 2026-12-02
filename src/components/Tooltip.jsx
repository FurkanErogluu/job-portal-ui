import { cloneElement, useId } from "react";

export const Tooltip = ({ content, children }) => {
  const id = useId();

  return (
    <span className="group/tooltip relative inline-flex">
      {cloneElement(children, { "aria-describedby": id })}
      <span
        id={id}
        role="tooltip"
        className="pointer-events-none invisible absolute bottom-full left-1/2 z-20 mb-3 w-max max-w-[12rem] -translate-x-1/2 rounded-lg border border-gray-700/50 bg-gray-800 px-3 py-2 text-center text-xs leading-relaxed text-gray-200 opacity-0 shadow-lg transition-all duration-300 group-hover/tooltip:visible group-hover/tooltip:opacity-100 group-focus-within/tooltip:visible group-focus-within/tooltip:opacity-100 sm:max-w-xs"
      >
        {content}
        <span className="absolute left-1/2 top-full -mt-1 h-2 w-2 -translate-x-1/2 rotate-45 border-b border-r border-gray-700/50 bg-gray-800"></span>
      </span>
    </span>
  );
};
