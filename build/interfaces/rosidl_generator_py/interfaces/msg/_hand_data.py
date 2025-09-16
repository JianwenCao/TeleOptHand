# generated from rosidl_generator_py/resource/_idl.py.em
# with input from interfaces:msg/HandData.idl
# generated code does not contain a copyright notice


# Import statements for member types

# Member 'h'
import array  # noqa: E402, I100

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_HandData(type):
    """Metaclass of message 'HandData'."""

    _CREATE_ROS_MESSAGE = None
    _CONVERT_FROM_PY = None
    _CONVERT_TO_PY = None
    _DESTROY_ROS_MESSAGE = None
    _TYPE_SUPPORT = None

    __constants = {
    }

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'interfaces.msg.HandData')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__hand_data
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__hand_data
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__hand_data
            cls._TYPE_SUPPORT = module.type_support_msg__msg__hand_data
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__hand_data

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class HandData(metaclass=Metaclass_HandData):
    """Message class 'HandData'."""

    __slots__ = [
        '_index',
        '_middle',
        '_pinky',
        '_ring',
        '_thumb_yaw',
        '_thumb_pitch',
        '_h',
        '_hand_label',
    ]

    _fields_and_field_types = {
        'index': 'double',
        'middle': 'double',
        'pinky': 'double',
        'ring': 'double',
        'thumb_yaw': 'double',
        'thumb_pitch': 'double',
        'h': 'sequence<double>',
        'hand_label': 'string',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.BasicType('double'),  # noqa: E501
        rosidl_parser.definition.UnboundedSequence(rosidl_parser.definition.BasicType('double')),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.index = kwargs.get('index', float())
        self.middle = kwargs.get('middle', float())
        self.pinky = kwargs.get('pinky', float())
        self.ring = kwargs.get('ring', float())
        self.thumb_yaw = kwargs.get('thumb_yaw', float())
        self.thumb_pitch = kwargs.get('thumb_pitch', float())
        self.h = array.array('d', kwargs.get('h', []))
        self.hand_label = kwargs.get('hand_label', str())

    def __repr__(self):
        typename = self.__class__.__module__.split('.')
        typename.pop()
        typename.append(self.__class__.__name__)
        args = []
        for s, t in zip(self.__slots__, self.SLOT_TYPES):
            field = getattr(self, s)
            fieldstr = repr(field)
            # We use Python array type for fields that can be directly stored
            # in them, and "normal" sequences for everything else.  If it is
            # a type that we store in an array, strip off the 'array' portion.
            if (
                isinstance(t, rosidl_parser.definition.AbstractSequence) and
                isinstance(t.value_type, rosidl_parser.definition.BasicType) and
                t.value_type.typename in ['float', 'double', 'int8', 'uint8', 'int16', 'uint16', 'int32', 'uint32', 'int64', 'uint64']
            ):
                if len(field) == 0:
                    fieldstr = '[]'
                else:
                    assert fieldstr.startswith('array(')
                    prefix = "array('X', "
                    suffix = ')'
                    fieldstr = fieldstr[len(prefix):-len(suffix)]
            args.append(s[1:] + '=' + fieldstr)
        return '%s(%s)' % ('.'.join(typename), ', '.join(args))

    def __eq__(self, other):
        if not isinstance(other, self.__class__):
            return False
        if self.index != other.index:
            return False
        if self.middle != other.middle:
            return False
        if self.pinky != other.pinky:
            return False
        if self.ring != other.ring:
            return False
        if self.thumb_yaw != other.thumb_yaw:
            return False
        if self.thumb_pitch != other.thumb_pitch:
            return False
        if self.h != other.h:
            return False
        if self.hand_label != other.hand_label:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def index(self):
        """Message field 'index'."""
        return self._index

    @index.setter
    def index(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'index' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'index' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._index = value

    @builtins.property
    def middle(self):
        """Message field 'middle'."""
        return self._middle

    @middle.setter
    def middle(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'middle' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'middle' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._middle = value

    @builtins.property
    def pinky(self):
        """Message field 'pinky'."""
        return self._pinky

    @pinky.setter
    def pinky(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'pinky' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'pinky' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._pinky = value

    @builtins.property
    def ring(self):
        """Message field 'ring'."""
        return self._ring

    @ring.setter
    def ring(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'ring' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'ring' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._ring = value

    @builtins.property
    def thumb_yaw(self):
        """Message field 'thumb_yaw'."""
        return self._thumb_yaw

    @thumb_yaw.setter
    def thumb_yaw(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'thumb_yaw' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'thumb_yaw' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._thumb_yaw = value

    @builtins.property
    def thumb_pitch(self):
        """Message field 'thumb_pitch'."""
        return self._thumb_pitch

    @thumb_pitch.setter
    def thumb_pitch(self, value):
        if __debug__:
            assert \
                isinstance(value, float), \
                "The 'thumb_pitch' field must be of type 'float'"
            assert not (value < -1.7976931348623157e+308 or value > 1.7976931348623157e+308) or math.isinf(value), \
                "The 'thumb_pitch' field must be a double in [-1.7976931348623157e+308, 1.7976931348623157e+308]"
        self._thumb_pitch = value

    @builtins.property
    def h(self):
        """Message field 'h'."""
        return self._h

    @h.setter
    def h(self, value):
        if isinstance(value, array.array):
            assert value.typecode == 'd', \
                "The 'h' array.array() must have the type code of 'd'"
            self._h = value
            return
        if __debug__:
            from collections.abc import Sequence
            from collections.abc import Set
            from collections import UserList
            from collections import UserString
            assert \
                ((isinstance(value, Sequence) or
                  isinstance(value, Set) or
                  isinstance(value, UserList)) and
                 not isinstance(value, str) and
                 not isinstance(value, UserString) and
                 all(isinstance(v, float) for v in value) and
                 all(not (val < -1.7976931348623157e+308 or val > 1.7976931348623157e+308) or math.isinf(val) for val in value)), \
                "The 'h' field must be a set or sequence and each value of type 'float' and each double in [-179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000, 179769313486231570814527423731704356798070567525844996598917476803157260780028538760589558632766878171540458953514382464234321326889464182768467546703537516986049910576551282076245490090389328944075868508455133942304583236903222948165808559332123348274797826204144723168738177180919299881250404026184124858368.000000]"
        self._h = array.array('d', value)

    @builtins.property
    def hand_label(self):
        """Message field 'hand_label'."""
        return self._hand_label

    @hand_label.setter
    def hand_label(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'hand_label' field must be of type 'str'"
        self._hand_label = value
