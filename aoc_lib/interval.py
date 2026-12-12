from __future__ import annotations


class Interval:
    start: int
    end: int
    label: str

    def __init__(self, start: int, end: int, label: str = "bad"):
        self.start = start
        self.end = end
        self.label = label

    def __str__(self):
        return f"Interval(start={self.start}, end={self.end}, label={self.label})"

    def __repr__(self):
        return f"Interval(start={self.start}, end={self.end}, label={self.label})"

    def __eq__(self, other):
        return (
            self.start == other.start
            and self.end == other.end
            and self.label == other.label
        )

    def length(self) -> int:
        return self.end - self.start

    def contains(self, other: Interval) -> bool:
        return self.start <= other.start and self.end >= other.end

    def contains_val(self, val: int) -> bool:
        return self.start <= val and val < self.end

    def overlap_other(self, other: Interval) -> bool:
        return (
            self.contains(other)
            or other.contains(self)
            or (self.start > other.start and self.start > other.end)
            or (self.end > other.start and self.end < other.end)
        )

    @classmethod
    def overlap(cls, a: Interval, b: Interval) -> bool:
        return (
            a.contains(b)
            or b.contains(a)
            or (a.start > b.start and a.start < b.end)
            or (a.end > b.start and a.end < b.end)
        )

    @classmethod
    def intersection(
        cls, a: Interval, b: Interval
    ) -> tuple[Interval, list[Interval], list[Interval]]:
        # returns intersecting interval, intervals only in a, intervals only in b
        result = None
        only_a = [a]
        only_b = [b]
        if cls.overlap(a, b):
            if a.contains(b):
                result = b
                only_a = list()
                if a.start != b.start:
                    only_a.append(Interval(a.start, b.start))
                if a.end != b.end:
                    only_a.append(Interval(b.end, a.end))
                only_b = list()
            elif b.contains(a):
                result = a
                only_b = list()
                if a.start != b.start:
                    only_b.append(Interval(b.start, a.start))
                if a.end != b.end:
                    only_b.append(Interval(a.end, b.end))
                only_a = list()
            elif b.contains_val(a.start):
                result = Interval(a.start, b.end)
                only_b = [Interval(b.start, a.start)]
                only_a = [Interval(b.end, a.end)]
            elif a.contains_val(b.start):
                result = Interval(b.start, a.end)
                only_b = [Interval(a.end, b.end)]
                only_a = [Interval(a.start, b.start)]
        return result, only_a, only_b

    @classmethod
    def join(cls, a: Interval, b: Interval) -> Interval:
        """If intervals overlap or connect ((a,b) and (b,c)) joins them into one interval, else None"""
        if cls.overlap(a, b) or a.end == b.start or b.end == a.start:
            return Interval(min((a.start, b.start)), max((a.end, b.end)))

    @classmethod
    def join_list(cls, list_a: list[Interval]) -> list[Interval]:
        """Returs a list of intervals with minimal number of intervals after joining them"""
        joined = list()
        ordered = sorted(list_a, key=lambda x: x.start)
        joining = None
        for interval in ordered:
            if joining is None:
                joining = interval
            elif (
                cls.overlap(joining, interval)
                or joining.end == interval.start
                or joining.start == interval.end
            ):
                joining = cls.join(joining, interval)
            else:
                joined.append(joining)
                joining = interval
        joined.append(joining)
        return joined

    @classmethod
    def least_common_intervals(
        cls, list_a: list[Interval], list_b: list[Interval]
    ) -> list[Interval]:
        """If you have two full sets of intervals over the same space (e.g. 0,inf), this partitions the space so that you are able to read the space and for each subinterval you can judge whether it belongs to a or b (or both)"""
        start_points = list(set([x.start for x in list_a] + [x.start for x in list_b]))
        end_points = list(set([x.end for x in list_a] + [x.end for x in list_b]))
        points = sorted(start_points + end_points)
        intervals = list()
        for i in range(0, len(points), 2):
            intervals.append(Interval(points[i], points[i + 1]))
        return intervals

    @classmethod
    def label_mask(cls, list_a: list[Interval], mask: list[Interval]) -> None:
        for x in list_a:
            for y in mask:
                if y.contains(x):
                    x.label = y.label
                    break

    @classmethod
    def fill_holes(cls, list_a: list[Interval], label: str = "bad") -> list[Interval]:
        s = sorted(list_a, key=lambda a: a.start)
        to_append = list()
        for i in range(len(list_a) - 1):
            if s[i].end + 1 != s[i + 1].start:
                to_append.append(Interval(s[i].end + 1, s[i + 1].start - 1, label))
        return sorted(list_a + to_append, key=lambda a: a.start)

    @classmethod
    def normalize(cls, list_a: list[Interval], label: str = "bad") -> list[Interval]:
        """adds interval from 0 to first point, adds interval from last point to infinity"""
        intervals = list()
        s = sorted(list_a, key=lambda a: a.start)
        for i in range(len(list_a)):
            a = s[i]
            if i == 0 and a.start != 0:
                intervals.append(Interval(0, a.start - 1, label))
            intervals.append(a)
            if i == len(list_a) - 1 and a.end != float("inf"):
                intervals.append(Interval(a.end + 1, float("inf"), label))
        return intervals

    @classmethod
    def find_intervals(cls, list_a: list[Interval], b: Interval) -> list[Interval]:
        return [i for i in list_a if b.contains(i)]
