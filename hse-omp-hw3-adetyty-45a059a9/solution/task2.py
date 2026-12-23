def implicit(objs):
    if not isinstance(objs, tuple):
        objs = (objs,)

    def decorator(cls):
        def get_attr(self, name):
            for obj in reversed(objs):
                try:
                    return getattr(obj, name)
                except AttributeError:
                    pass
            raise AttributeError(name)

        cls.__getattr__ = get_attr
        return cls

    return decorator
