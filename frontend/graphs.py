import pyqtgraph as pg

from collections import deque


class LiveGraph(pg.PlotWidget):

    def __init__(self, title):
        super().__init__()

        self.setTitle(title)

        self.setYRange(0, 100)

        self.showGrid(
            x=True,
            y=True
        )

        self.data = deque(
            [0] * 60,
            maxlen=60
        )

        self.curve = self.plot(
            list(self.data),
            pen=pg.mkPen(
                width=3
            )
        )

    def update_graph(self, value):

        self.data.append(value)

        self.curve.setData(
            list(self.data)
        )

        max_value = max(self.data)

        if max_value > 0:
            self.setYRange(
                0,
                max_value * 1.2
            )