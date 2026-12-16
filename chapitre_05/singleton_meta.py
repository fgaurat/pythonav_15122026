

from typing import Any


class SingletonMeta(type):

    instance = None

    def __call__(self, *args: Any, **kwds: Any) -> Any:

        if self.instance is None:
            self.instance = super().__call__(*args,**kwds)
        else:
            self.instance.__init__(*args,**kwds)

        return self.instance