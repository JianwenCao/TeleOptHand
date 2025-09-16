// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from interfaces:msg/HandData.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__MSG__DETAIL__HAND_DATA__TRAITS_HPP_
#define INTERFACES__MSG__DETAIL__HAND_DATA__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "interfaces/msg/detail/hand_data__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace interfaces
{

namespace msg
{

inline void to_flow_style_yaml(
  const HandData & msg,
  std::ostream & out)
{
  out << "{";
  // member: index
  {
    out << "index: ";
    rosidl_generator_traits::value_to_yaml(msg.index, out);
    out << ", ";
  }

  // member: middle
  {
    out << "middle: ";
    rosidl_generator_traits::value_to_yaml(msg.middle, out);
    out << ", ";
  }

  // member: pinky
  {
    out << "pinky: ";
    rosidl_generator_traits::value_to_yaml(msg.pinky, out);
    out << ", ";
  }

  // member: ring
  {
    out << "ring: ";
    rosidl_generator_traits::value_to_yaml(msg.ring, out);
    out << ", ";
  }

  // member: thumb_yaw
  {
    out << "thumb_yaw: ";
    rosidl_generator_traits::value_to_yaml(msg.thumb_yaw, out);
    out << ", ";
  }

  // member: thumb_pitch
  {
    out << "thumb_pitch: ";
    rosidl_generator_traits::value_to_yaml(msg.thumb_pitch, out);
    out << ", ";
  }

  // member: h
  {
    if (msg.h.size() == 0) {
      out << "h: []";
    } else {
      out << "h: [";
      size_t pending_items = msg.h.size();
      for (auto item : msg.h) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: hand_label
  {
    out << "hand_label: ";
    rosidl_generator_traits::value_to_yaml(msg.hand_label, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const HandData & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: index
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "index: ";
    rosidl_generator_traits::value_to_yaml(msg.index, out);
    out << "\n";
  }

  // member: middle
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "middle: ";
    rosidl_generator_traits::value_to_yaml(msg.middle, out);
    out << "\n";
  }

  // member: pinky
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "pinky: ";
    rosidl_generator_traits::value_to_yaml(msg.pinky, out);
    out << "\n";
  }

  // member: ring
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "ring: ";
    rosidl_generator_traits::value_to_yaml(msg.ring, out);
    out << "\n";
  }

  // member: thumb_yaw
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "thumb_yaw: ";
    rosidl_generator_traits::value_to_yaml(msg.thumb_yaw, out);
    out << "\n";
  }

  // member: thumb_pitch
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "thumb_pitch: ";
    rosidl_generator_traits::value_to_yaml(msg.thumb_pitch, out);
    out << "\n";
  }

  // member: h
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.h.size() == 0) {
      out << "h: []\n";
    } else {
      out << "h:\n";
      for (auto item : msg.h) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: hand_label
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "hand_label: ";
    rosidl_generator_traits::value_to_yaml(msg.hand_label, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const HandData & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace msg

}  // namespace interfaces

namespace rosidl_generator_traits
{

[[deprecated("use interfaces::msg::to_block_style_yaml() instead")]]
inline void to_yaml(
  const interfaces::msg::HandData & msg,
  std::ostream & out, size_t indentation = 0)
{
  interfaces::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use interfaces::msg::to_yaml() instead")]]
inline std::string to_yaml(const interfaces::msg::HandData & msg)
{
  return interfaces::msg::to_yaml(msg);
}

template<>
inline const char * data_type<interfaces::msg::HandData>()
{
  return "interfaces::msg::HandData";
}

template<>
inline const char * name<interfaces::msg::HandData>()
{
  return "interfaces/msg/HandData";
}

template<>
struct has_fixed_size<interfaces::msg::HandData>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<interfaces::msg::HandData>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<interfaces::msg::HandData>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // INTERFACES__MSG__DETAIL__HAND_DATA__TRAITS_HPP_
