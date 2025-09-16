// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from interfaces:msg/HandData.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__MSG__DETAIL__HAND_DATA__BUILDER_HPP_
#define INTERFACES__MSG__DETAIL__HAND_DATA__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "interfaces/msg/detail/hand_data__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace interfaces
{

namespace msg
{

namespace builder
{

class Init_HandData_hand_label
{
public:
  explicit Init_HandData_hand_label(::interfaces::msg::HandData & msg)
  : msg_(msg)
  {}
  ::interfaces::msg::HandData hand_label(::interfaces::msg::HandData::_hand_label_type arg)
  {
    msg_.hand_label = std::move(arg);
    return std::move(msg_);
  }

private:
  ::interfaces::msg::HandData msg_;
};

class Init_HandData_h
{
public:
  explicit Init_HandData_h(::interfaces::msg::HandData & msg)
  : msg_(msg)
  {}
  Init_HandData_hand_label h(::interfaces::msg::HandData::_h_type arg)
  {
    msg_.h = std::move(arg);
    return Init_HandData_hand_label(msg_);
  }

private:
  ::interfaces::msg::HandData msg_;
};

class Init_HandData_thumb_pitch
{
public:
  explicit Init_HandData_thumb_pitch(::interfaces::msg::HandData & msg)
  : msg_(msg)
  {}
  Init_HandData_h thumb_pitch(::interfaces::msg::HandData::_thumb_pitch_type arg)
  {
    msg_.thumb_pitch = std::move(arg);
    return Init_HandData_h(msg_);
  }

private:
  ::interfaces::msg::HandData msg_;
};

class Init_HandData_thumb_yaw
{
public:
  explicit Init_HandData_thumb_yaw(::interfaces::msg::HandData & msg)
  : msg_(msg)
  {}
  Init_HandData_thumb_pitch thumb_yaw(::interfaces::msg::HandData::_thumb_yaw_type arg)
  {
    msg_.thumb_yaw = std::move(arg);
    return Init_HandData_thumb_pitch(msg_);
  }

private:
  ::interfaces::msg::HandData msg_;
};

class Init_HandData_ring
{
public:
  explicit Init_HandData_ring(::interfaces::msg::HandData & msg)
  : msg_(msg)
  {}
  Init_HandData_thumb_yaw ring(::interfaces::msg::HandData::_ring_type arg)
  {
    msg_.ring = std::move(arg);
    return Init_HandData_thumb_yaw(msg_);
  }

private:
  ::interfaces::msg::HandData msg_;
};

class Init_HandData_pinky
{
public:
  explicit Init_HandData_pinky(::interfaces::msg::HandData & msg)
  : msg_(msg)
  {}
  Init_HandData_ring pinky(::interfaces::msg::HandData::_pinky_type arg)
  {
    msg_.pinky = std::move(arg);
    return Init_HandData_ring(msg_);
  }

private:
  ::interfaces::msg::HandData msg_;
};

class Init_HandData_middle
{
public:
  explicit Init_HandData_middle(::interfaces::msg::HandData & msg)
  : msg_(msg)
  {}
  Init_HandData_pinky middle(::interfaces::msg::HandData::_middle_type arg)
  {
    msg_.middle = std::move(arg);
    return Init_HandData_pinky(msg_);
  }

private:
  ::interfaces::msg::HandData msg_;
};

class Init_HandData_index
{
public:
  Init_HandData_index()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_HandData_middle index(::interfaces::msg::HandData::_index_type arg)
  {
    msg_.index = std::move(arg);
    return Init_HandData_middle(msg_);
  }

private:
  ::interfaces::msg::HandData msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::interfaces::msg::HandData>()
{
  return interfaces::msg::builder::Init_HandData_index();
}

}  // namespace interfaces

#endif  // INTERFACES__MSG__DETAIL__HAND_DATA__BUILDER_HPP_
