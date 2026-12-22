// 知识题单独即时判分。只用复核过的题干与选项，不显示来源中已经标亮的答案。
type Quiz = {
  question: string;
  options: string[];
  answer: number;
  why: string;
  code?: string;
};
const quizzes = new Map<string, Quiz>();
function add(
  id: string,
  question: string,
  options: string[],
  correct: string,
  why: string,
  code?: string,
) {
  if (
    !options.includes(correct) ||
    new Set(options).size !== options.length ||
    quizzes.has(id)
  )
    throw new Error(id);
  quizzes.set(id, {
    question,
    options,
    answer: options.indexOf(correct),
    why,
    code,
  });
}
add(
  'oa-meshy-1',
  '典型扩散模型的正向过程和反向过程分别做什么？',
  [
    '单次前向计算直接生成图像',
    '正向逐步去噪，反向逐步加噪',
    '正向逐步加噪，反向学习逐步去噪',
    '两个过程都依赖对抗判别器',
  ],
  '正向逐步加噪，反向学习逐步去噪',
  '正向过程逐步破坏数据结构，反向模型从噪声中逐步还原数据。',
);
add(
  'oa-meshy-2',
  '关于 KL 散度 D(P ‖ Q)，哪项成立？',
  [
    '交换 P 和 Q 后结果不变',
    '满足三角不等式',
    '非负，且仅在两个分布几乎处处相同时为零',
    '两个分布的支持集不同时可能为负',
  ],
  '非负，且仅在两个分布几乎处处相同时为零',
  '由吉布斯不等式可知 KL 散度非负。它通常不对称，也可能为正无穷。',
);
add(
  'oa-meshy-3',
  '输入趋近正无穷和负无穷时，哪个激活函数两端都会饱和？',
  ['ReLU', 'Tanh', 'SiLU', 'Leaky ReLU'],
  'Tanh',
  'Tanh 两端分别趋近 1 和 −1，导数都趋近零。',
);
add(
  'oa-meshy-4',
  'RoPE 怎样让注意力分数反映相对位置？',
  [
    '给每个词向量加绝对位置向量',
    '按位置旋转查询和键向量',
    '学习一张绝对位置表',
    '只旋转值向量',
  ],
  '按位置旋转查询和键向量',
  '查询和键做内积时，两次旋转的角度差对应相对位置。',
);
add(
  'oa-meshy-5',
  '经典 Transformer 单层前馈网络中，ReLU 或 GELU 一共用几次？',
  ['1', '2', '3', '4'],
  '1',
  '两次线性变换之间有一次非线性激活。',
);
add(
  'oa-meshy-6',
  '多分类常用 Softmax 配合交叉熵，主要原因是什么？',
  [
    '让预测尽量均匀',
    '与零一损失完全相同',
    '便于梯度优化，并对真实类别概率过低的情况施加强惩罚',
    '训练时无需标签',
  ],
  '便于梯度优化，并对真实类别概率过低的情况施加强惩罚',
  '单个样本的损失为真实类别概率的负对数。概率接近零时，损失迅速增加。',
);
add(
  'oa-paycom-1',
  'Java 子类提供与父类实例方法相同签名的具体实现，运行时按对象类型调用。这个机制叫什么？',
  ['重载', '重写', '装箱', '类型擦除'],
  '重写',
  '重写改变继承方法的实现，重载依靠不同的参数列表区分方法。',
);
add(
  'oa-paycom-3',
  '常规函数调用中，哪种结构按后进先出的顺序管理调用记录？',
  ['堆', '调用栈', '哈希表', '队列'],
  '调用栈',
  '调用进入新栈帧，返回时先退出最内层栈帧。',
);
add(
  'oa-paycom-5',
  '重写 Java 方法 public void add(int a) 时，返回类型必须是什么？',
  ['void', 'int', '任意类型'],
  'void',
  '父类方法返回 void，重写时也必须返回 void。',
);
add(
  'oa-paycom-7',
  'HTTP DELETE 已完成，服务端不返回响应内容，以下哪个状态码最贴切？',
  ['201', '202', '200', '402', '409', '以上都不是'],
  '以上都不是',
  '无响应内容时适合 204。若返回操作结果，也可能是 200。202 表示已接受但尚未完成。',
);
add(
  'oa-paycom-8',
  '哪个不属于常用的标准 HTTP 请求方法？',
  ['GET', 'POST', 'DELETE', 'REMOVE', 'PUT', 'PATCH'],
  'REMOVE',
  '删除资源用 DELETE。REMOVE 不在这组标准方法中。',
);
add(
  'oa-paycom-9',
  '独立验证一个程序组件的行为，属于哪种测试？',
  ['回归测试', '单元测试', '安全测试', '冒烟测试'],
  '单元测试',
  '单元测试单独检查一个函数、类或模块。',
);
add(
  'oa-paycom-10',
  '关于 JavaScript，哪句话有误？',
  [
    '区分大小写',
    '每条语句都必须显式写分号',
    '可以用花括号组织语句块',
    '变量可以绑定不同类型的值',
  ],
  '每条语句都必须显式写分号',
  'JavaScript 在满足语法规则时会自动插入分号。',
);
add(
  'oa-paycom-11',
  '哪一行使用 JavaScript 数组字面量创建数组？',
  [
    'var items = ["Orange", "Apple"];',
    'var items = {"Orange", "Apple"};',
    'var items = new array("Orange", "Apple");',
    'var items[] = {"Orange", "Apple"};',
  ],
  'var items = ["Orange", "Apple"];',
  '数组字面量用方括号。内置构造函数 Array 的首字母大写。',
);
add(
  'oa-paycom-12',
  '下面的 C 代码会发生什么？',
  ['编译错误', '输出 Hello World', '输出 World Hello', '输出 World World'],
  '编译错误',
  '数组不能作为整体赋值的左操作数。可以在容量足够时复制字符串内容。',
  'char a[] = "Hello", b[] = "World";\na = b;\nprintf("%s %s", a, b);',
);
add(
  'oa-paycom-13',
  '键和值都是整数的哈希表，以下哪组键值对可以在同一时刻出现？',
  ['1→10，2→10，3→10，4→10', '1→10，1→20', '2→10，2→30', '3→20，3→30'],
  '1→10，2→10，3→10，4→10',
  '普通映射要求键唯一，多个不同键可以映射到同一个值。',
);
add(
  'oa-paycom-14',
  '哪个 HTTP 状态码表示服务器内部错误？',
  ['100', '200', '400', '500'],
  '500',
  '500 表示服务器内部错误。400 表示客户端请求有误。',
);
add(
  'oa-paycom-16',
  '下列 Java 代码中 badMethod 为空且正常返回，最终输出什么？',
  ['AC', 'BC', 'ACD', 'ABCD'],
  'ACD',
  '正常执行打印 A，跳过 catch，进入 finally 打印 C，最后打印 D。',
  'try { badMethod(); System.out.print("A"); }\ncatch (Exception e) { System.out.print("B"); }\nfinally { System.out.print("C"); }\nSystem.out.print("D");',
);
add(
  'oa-paycom-17',
  '哪个不是 JavaScript 的原始类型？',
  ['Array', 'Number', 'String', 'Boolean'],
  'Array',
  '数组属于对象，可以通过 Array.isArray 判断。',
);
add(
  'oa-paycom-18',
  '浏览器中正常执行下面的代码，控制台按什么顺序输出？',
  ['1 2 3 4', '4 3 2 1', '1 4 3 2', '1 3 4 2'],
  '1 4 3 2',
  '先执行同步代码 1 和 4，随后执行零延迟回调 3，最后执行一秒延迟的回调 2。',
  'console.log(1);\nsetTimeout(() => console.log(2), 1000);\nsetTimeout(() => console.log(3), 0);\nconsole.log(4);',
);
add(
  'oa-paycom-19',
  '下面的 Java 代码会打印什么？',
  ['ok', 'dokey', 'ok dokey', '编译错误'],
  'dokey',
  '先算按位与，再算按位或。第一个条件为假，第二个条件最后与 true 做或运算，结果为真。',
  'boolean a = true, b = false, c = true;\nif (a & b | b & c | b) System.out.print("ok ");\nif (a & b | b & c | b | a) System.out.print("dokey");',
);
add(
  'oa-paycom-20',
  '对于 C 程序中实际使用、具有外部链接的普通全局变量，哪种写法符合要求？',
  [
    '声明和外部定义都可以重复',
    '声明与定义完全相同',
    '可以多次兼容声明，但只能有一个外部定义',
    '只能声明一次，可以多次外部定义',
  ],
  '可以多次兼容声明，但只能有一个外部定义',
  '头文件可以用 extern 声明同一变量，在一个源文件中给出外部定义。',
);
export function oaQuiz(id: string) {
  return quizzes.get(id);
}
export function gradeQuiz(id: string, choice: number) {
  const q = oaQuiz(id);
  if (
    !q ||
    !Number.isInteger(choice) ||
    choice < 0 ||
    choice >= q.options.length
  )
    return null;
  return (
    (choice === q.answer
      ? '回答正确。'
      : '回答有误。正确答案是「' + q.options[q.answer] + '」。') + q.why
  );
}
add(
  'oa-sig-7',
  '农场里有牛、鸡和蜘蛛，共 520 条腿。鸡的数量是牛的两倍，蜘蛛的数量是鸡的两倍。共有多少只蜘蛛？',
  ['13', '26', '52', '65'],
  '52',
  '每组 1 头牛、2 只鸡和 4 只蜘蛛，共 40 条腿。520 ÷ 40 = 13 组，所以有 52 只蜘蛛。',
);
