#!/usr/bin/env python3
# 从原始 global.pcd 重画：全局俯视、主图书馆局部俯视、回环区域剖面
# 支持 PCD ascii / binary；binary_compressed 需要先用 pcl_convert_pcd_ascii_binary 转换。
import os
import sys
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.expanduser("~/work/deep_s10_bounty")


def read_pcd(path):
    with open(path, "rb") as f:
        fields, sizes, types, counts = [], [], [], []
        npoints = 0
        data_kind = None
        while True:
            line = f.readline()
            if not line:
                raise RuntimeError("PCD header ended unexpectedly")
            text = line.decode("ascii", errors="replace").strip()
            if text.startswith("#") or not text:
                continue
            key, _, value = text.partition(" ")
            key = key.upper()
            if key == "FIELDS":
                fields = value.split()
            elif key == "SIZE":
                sizes = [int(v) for v in value.split()]
            elif key == "TYPE":
                types = value.split()
            elif key == "COUNT":
                counts = [int(v) for v in value.split()]
            elif key == "WIDTH":
                width = int(value)
            elif key == "HEIGHT":
                height = int(value)
            elif key == "POINTS":
                npoints = int(value)
            elif key == "DATA":
                data_kind = value.strip().lower()
                break
        if counts == []:
            counts = [1] * len(fields)
        if data_kind == "ascii":
            arr = np.loadtxt(f, dtype=np.float64)
            arr = np.atleast_2d(arr)
            xyz = arr[:, :3]
        elif data_kind == "binary":
            np_type = {"F": "f", "U": "u", "I": "i"}
            dt = []
            for name, size, typ, cnt in zip(fields, sizes, types, counts):
                dt.append((name, f"{np_type[typ]}{size}", (cnt,) if cnt > 1 else ()))
            buf = f.read(npoints * np.dtype(dt).itemsize)
            arr = np.frombuffer(buf, dtype=dt, count=npoints)
            xyz = np.stack([arr["x"], arr["y"], arr["z"]], axis=1).astype(np.float64)
        else:
            raise RuntimeError(f"unsupported DATA {data_kind}; convert to ascii/binary first")
    return xyz


def top_view(xyz, out, title, xlim=None, ylim=None, point_size=0.15):
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.scatter(xyz[:, 0], xyz[:, 1], s=point_size, c=xyz[:, 2], cmap="viridis", linewidths=0)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel("x [m]"); ax.set_ylabel("y [m]")
    ax.set_title(title)
    if xlim: ax.set_xlim(*xlim)
    if ylim: ax.set_ylim(*ylim)
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(out, dpi=180)
    plt.close(fig)


def section_view(xyz, out, roi):
    ox, oy, oz = roi["origin"]
    dx, dy = roi["direction"]
    thick = roi["thickness"]
    norm = np.hypot(dx, dy)
    ux, uy = dx / norm, dy / norm
    vx, vy = -uy, ux
    rx, ry, rz = xyz[:, 0] - ox, xyz[:, 1] - oy, xyz[:, 2] - oz
    s = rx * vx + ry * vy
    t = rx * ux + ry * uy
    m = np.abs(s) <= thick / 2.0
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.scatter(t[m], rz[m], s=0.5, c="k", linewidths=0)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel("distance along section [m]"); ax.set_ylabel("z [m]")
    ax.set_title("Loop section (fixed thickness %.2f m)" % thick)
    if "section_xlim" in roi: ax.set_xlim(*roi["section_xlim"])
    if "section_zlim" in roi: ax.set_ylim(*roi["section_zlim"])
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(out, dpi=180)
    plt.close(fig)


def main():
    map_dir = sys.argv[1] if len(sys.argv) > 1 else f"{ROOT}/data/maps/libraryf"
    outdir = sys.argv[2] if len(sys.argv) > 2 else f"{ROOT}/evidence/03_slam/20261205_233800/figures"
    os.makedirs(outdir, exist_ok=True)
    pcd = os.path.join(map_dir, "global.pcd")
    if not os.path.isfile(pcd):
        print(f"MISSING_PCD={pcd}")
        return 2
    xyz = read_pcd(pcd)
    print("points", len(xyz), "bounds", xyz.min(0), xyz.max(0))
    top_view(xyz, f"{outdir}/overview.png", "LibraryF global map (top view)")
    roi_path = os.path.join(outdir, "roi.json")
    if os.path.isfile(roi_path):
        roi = json.load(open(roi_path))
        if "building_roi" in roi:
            x0, y0, x1, y1 = roi["building_roi"]
            top_view(xyz, f"{outdir}/building_top.png", "Main library (fixed ROI)", (x0, x1), (y0, y1))
        if "section" in roi:
            section_view(xyz, f"{outdir}/loop_section.png", roi["section"])
    else:
        print("ROI_NOT_DEFINED: 先按总览图人工确定 building_roi / section，再写入 roi.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
