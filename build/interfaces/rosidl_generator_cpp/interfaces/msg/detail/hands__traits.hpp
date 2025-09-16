// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from interfaces:msg/Hands.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__MSG__DETAIL__HANDS__TRAITS_HPP_
#define INTERFACES__MSG__DETAIL__HANDS__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "interfaces/msg/detail/hands__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'hands'
#include "interfaces/msg/detail/hand_data__traits.hpp"

namespace interfaces
{

namespace msg
{

inline void to_flow_style_yaml(
  const Hands & msg,
  std::ostream & out)
{
  out << "{";
  // member: hands
  {
    if (msg.hands.size() == 0) {
      out << "hands: []";
    } else {
      out << "hands: [";
      size_t pending_items = msg.hands.size();
      for (auto item : msg.hands) {
        to_flow_style_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const Hands & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: hands
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.hands.size() == 0) {
      out << "hands: []\n";
    } else {
      out << "hands:\n";
      for (auto item : msg.hands) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "-\n";
        to_block_style_yaml(item, out, indentation + 2);
      }
    }
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const Hands & msg, bool use_flow_style = false)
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
  const interfaces::msg::Hands & msg,
  std::ostream & out, size_t indentation = 0)
{
  interfaces::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use interfaces::msg::to_yaml() instead")]]
inline std::string to_yaml(const interfaces::msg::Hands & msg)
{
  return interfaces::msg::to_yaml(msg);
}

template<>
inline const char * data_type<interfaces::msg::Hands>()
{
  return "interfaces::msg::Hands";
}

template<>
inline const char * name<interfaces::msg::Hands>()
{
  return "interfaces/msg/Hands";
}

template<>
struct has_fixed_size<interfaces::msg::Hands>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<interfaces::msg::Hands>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<interfaces::msg::Hands>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // INTERFACES__MSG__DETAIL__HANDS__TRAITS_HPP_
