import type { CSSProperties } from "react";
export { useState, useMemo, useRef, useEffect, useCallback, useReducer, Fragment } from "react";
export type { PointerEvent, ChangeEvent, CSSProperties, KeyboardEvent, MouseEvent, ReactNode } from "react";
export function Image(p: { src: string; alt: string; width?: number; ratio?: string; style?: CSSProperties }) {
  return <img src={p.src.replace("asset:", "./assets/")} alt={p.alt} style={{ width: p.width, aspectRatio: p.ratio, display: "block" }} />;
}
