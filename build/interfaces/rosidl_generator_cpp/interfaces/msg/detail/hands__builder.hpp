// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from interfaces:msg/Hands.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__MSG__DETAIL__HANDS__BUILDER_HPP_
#define INTERFACES__MSG__DETAIL__HANDS__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "interfaces/msg/detail/hands__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace interfaces
{

namespace msg
{

namespace builder
{

class Init_Hands_hands
{
public:
  Init_Hands_hands()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::interfaces::msg::Hands hands(::interfaces::msg::Hands::_hands_type arg)
  {
    msg_.hands = std::move(arg);
    return std::move(msg_);
  }

private:
  ::interfaces::msg::Hands msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::interfaces::msg::Hands>()
{
  return interfaces::msg::builder::Init_Hands_hands();
}

}  // namespace interfaces

#endif  // INTERFACES__MSG__DETAIL__HANDS__BUILDER_HPP_
