export type Rect = { x: number; y: number; width: number; height: number };
export type Region = Rect & { id: string };

// Coordinates are relative to the displayed image, excluding letterbox margins.
export function region(id: string, box: Rect, image: Rect): Region {
  if (!id.trim() || ![box.x,box.y,box.width,box.height,image.x,image.y,image.width,image.height].every(Number.isFinite)
    || image.width <= 0 || image.height <= 0) throw new RangeError("invalid region or image");
  const clamp = (v: number) => Math.min(1, Math.max(0, v));
  const x1 = clamp((box.x - image.x) / image.width);
  const x2 = clamp((box.x + box.width - image.x) / image.width);
  const y1 = clamp((box.y - image.y) / image.height);
  const y2 = clamp((box.y + box.height - image.y) / image.height);
  if (x1 === x2 || y1 === y2) throw new RangeError("empty selection");
  return { id, x: Math.min(x1,x2), y: Math.min(y1,y2),
    width: Math.abs(x2-x1), height: Math.abs(y2-y1) };
}

export function masks(regions: Region[], target: string, revealed = false, hideOthers = true) {
  const ids = new Set(regions.map(r => r.id));
  if (ids.size !== regions.length || !ids.has(target)) throw new Error("invalid region IDs");
  return regions.filter(r => r.id === target ? !revealed : hideOthers);
}
