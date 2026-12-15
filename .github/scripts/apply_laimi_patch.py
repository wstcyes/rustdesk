import pathlib

def replace_once(path_str: str, old: str, new: str) -> None:
    p = pathlib.Path(path_str)
    text = p.read_text(encoding="utf-8")
    if old not in text:
        raise AssertionError(f"Pattern not found in {path_str}:\n{old}")
    count = text.count(old)
    if count != 1:
        raise AssertionError(f"Expected 1 occurrence in {path_str}, found {count}:\n{old}")
    p.write_text(text.replace(old, new, 1), encoding="utf-8")
    print(f"Patched {path_str}: {old[:40].strip()}...")

# 1. Self-hosted server & public key in libs/hbb_common/src/config.rs
replace_once(
    "libs/hbb_common/src/config.rs",
    'pub const RENDEZVOUS_SERVERS: &[&str] = &["rs-ny.rustdesk.com"];',
    'pub const RENDEZVOUS_SERVERS: &[&str] = &["106.54.29.200"];',
)
replace_once(
    "libs/hbb_common/src/config.rs",
    'pub const RS_PUB_KEY: &str = "OeVuKk5nlHiXp+APNn0Y3pC1Iwpwn44JGqrQCsWqmBw=";',
    'pub const RS_PUB_KEY: &str = "ryHt8GL3uJooD7s+HLC1sD4P9jXPXIgsrcT8jhLL8Ns=";',
)

# 2. Windows window title in flutter/windows/runner/main.cpp
replace_once(
    "flutter/windows/runner/main.cpp",
    'std::wstring app_name = L"RustDesk";',
    'std::wstring app_name = L"\\u83b1\\u7c73\\u8fdc\\u63a7";',
)

# 3. Tabbar title & dark cyber theme in flutter/lib/desktop/widgets/tabbar_widget.dart
replace_once(
    "flutter/lib/desktop/widgets/tabbar_widget.dart",
    '"RustDesk",',
    '"莱米远控",',
)
replace_once(
    "flutter/lib/desktop/widgets/tabbar_widget.dart",
    """  static const dark = TabbarTheme(
      selectedTabIconColor: MyTheme.accent,
      unSelectedTabIconColor: Color.fromARGB(255, 30, 65, 98),
      selectedTextColor: Colors.white,
      unSelectedTextColor: Color.fromARGB(255, 192, 192, 192),
      selectedIconColor: Color.fromARGB(255, 192, 192, 192),
      unSelectedIconColor: Color.fromARGB(255, 255, 255, 255),
      dividerColor: Color.fromARGB(255, 64, 64, 64),
      hoverColor: Colors.black26,
      closeHoverColor: Colors.black,
      selectedTabBackgroundColor: Colors.black26);""",
    """  static const dark = TabbarTheme(
      selectedTabIconColor: MyTheme.accent,
      unSelectedTabIconColor: Color(0xFF475569),
      selectedTextColor: Color(0xFFEEF2FF),
      unSelectedTextColor: Color(0xFF94A3B8),
      selectedIconColor: Color(0xFFEEF2FF),
      unSelectedIconColor: Color(0xFF94A3B8),
      dividerColor: Color(0x3838BDF8),
      hoverColor: Color(0xFF192038),
      closeHoverColor: Color(0xFF192038),
      selectedTabBackgroundColor: Color(0xFF13182B));""",
)

# 4. Laimi dark cyber theme & circular icon in flutter/lib/common.dart
replace_once(
    "flutter/lib/common.dart",
    """  static const Color accent = Color(0xFF0071FF);
  static const Color accent50 = Color(0x770071FF);
  static const Color accent80 = Color(0xAA0071FF);
  static const Color canvasColor = Color(0xFF212121);
  static const Color border = Color(0xFFCCCCCC);
  static const Color idColor = Color(0xFF00B6F0);
  static const Color darkGray = Color.fromARGB(255, 148, 148, 148);
  static const Color cmIdColor = Color(0xFF21790B);
  static const Color dark = Colors.black87;
  static const Color button = Color(0xFF2C8CFF);""",
    """  static const Color accent = Color(0xFF22D3EE);
  static const Color accent50 = Color(0x7722D3EE);
  static const Color accent80 = Color(0xAA22D3EE);
  static const Color canvasColor = Color(0xFF0B0E1A);
  static const Color border = Color(0xFFCCCCCC);
  static const Color idColor = Color(0xFF22D3EE);
  static const Color darkGray = Color.fromARGB(255, 148, 148, 148);
  static const Color cmIdColor = Color(0xFF21790B);
  static const Color dark = Colors.black87;
  static const Color button = Color(0xFF0EA5E9);""",
)

replace_once(
    "flutter/lib/common.dart",
    """  static final dark = ColorThemeExtension(
    border: Color(0xFF555555),
    border2: Color(0xFFE5E5E5),
    border3: Colors.white24,
    highlight: Color(0xFF3F3F3F),
    drag_indicator: Colors.grey,
    shadow: Colors.grey,
    errorBannerBg: Color(0xFF470F2D),
    me: Colors.greenAccent,
    toastBg: Colors.white.withOpacity(0.6),
    toastText: Colors.black,
    divider: Colors.white38,
  );""",
    """  static final dark = ColorThemeExtension(
    border: Color(0x3838BDF8),
    border2: Color(0xFF94A3B8),
    border3: Color(0x3838BDF8),
    highlight: Color(0xFF192038),
    drag_indicator: Colors.grey,
    shadow: Colors.grey,
    errorBannerBg: Color(0xFF3B1239),
    me: Color(0xFF22D3EE),
    toastBg: Colors.white.withOpacity(0.6),
    toastText: Colors.black,
    divider: Colors.white38,
  );""",
)

replace_once(
    "flutter/lib/common.dart",
    """    hoverColor: Color.fromARGB(255, 45, 46, 53),
    scaffoldBackgroundColor: Color(0xFF18191E),
    dialogBackgroundColor: Color(0xFF18191E),""",
    """    hoverColor: Color(0xFF192038),
    scaffoldBackgroundColor: Color(0xFF0B0E1A),
    dialogBackgroundColor: Color(0xFF13182B),""",
)

replace_once(
    "flutter/lib/common.dart",
    """        side: BorderSide(
          width: 1,
          color: Color(0xFF24252B),
        ),""",
    """        side: BorderSide(
          width: 1,
          color: Color(0x5522D3EE),
        ),""",
)

replace_once(
    "flutter/lib/common.dart",
    """    inputDecorationTheme: (isDesktop || isWebDesktop)
        ? InputDecorationTheme(
            fillColor: Color(0xFF24252B),""",
    """    inputDecorationTheme: (isDesktop || isWebDesktop)
        ? InputDecorationTheme(
            fillColor: Color(0xFF192038),""",
)

replace_once(
    "flutter/lib/common.dart",
    """    cardColor: Color(0xFF24252B),""",
    """    cardColor: Color(0xFF13182B),""",
)

replace_once(
    "flutter/lib/common.dart",
    """    elevatedButtonTheme: ElevatedButtonThemeData(
      style: ElevatedButton.styleFrom(
        backgroundColor: MyTheme.accent,
        foregroundColor: Colors.white,
        disabledForegroundColor: Colors.white70,
        disabledBackgroundColor: Colors.white10,""",
    """    elevatedButtonTheme: ElevatedButtonThemeData(
      style: ElevatedButton.styleFrom(
        backgroundColor: Color(0xFF0EA5E9),
        foregroundColor: Colors.white,
        disabledForegroundColor: Colors.white70,
        disabledBackgroundColor: Colors.white10,""",
)

replace_once(
    "flutter/lib/common.dart",
    """    outlinedButtonTheme: OutlinedButtonThemeData(
      style: OutlinedButton.styleFrom(
        backgroundColor: Color(0xFF24252B),""",
    """    outlinedButtonTheme: OutlinedButtonThemeData(
      style: OutlinedButton.styleFrom(
        backgroundColor: Color(0xFF13182B),""",
)

replace_once(
    "flutter/lib/common.dart",
    """    menuBarTheme: MenuBarThemeData(
        style: MenuStyle(
            backgroundColor: MaterialStatePropertyAll(Color(0xFF121212)))),
    colorScheme: ColorScheme.dark(
      primary: Colors.blue,
      secondary: accent,
      background: Color(0xFF24252B),
    ),""",
    """    menuBarTheme: MenuBarThemeData(
        style: MenuStyle(
            backgroundColor: MaterialStatePropertyAll(Color(0xFF0B0E1A)))),
    colorScheme: ColorScheme.dark(
      primary: Color(0xFF22D3EE),
      secondary: Color(0xFFE879F9),
      background: Color(0xFF13182B),
    ),""",
)

replace_once(
    "flutter/lib/common.dart",
    """  static ThemeMode themeModeFromString(String v) {
    switch (v) {
      case "light":
        return ThemeMode.light;
      case "dark":
        return ThemeMode.dark;
      default:
        return ThemeMode.system;
    }
  }""",
    """  static ThemeMode themeModeFromString(String v) {
    switch (v) {
      case "light":
        return ThemeMode.light;
      case "dark":
        return ThemeMode.dark;
      default:
        return ThemeMode.dark;
    }
  }""",
)

replace_once(
    "flutter/lib/common.dart",
    """Widget loadIcon(double size) {
  return Image.asset('assets/icon.png',
      width: size,
      height: size,
      errorBuilder: (ctx, error, stackTrace) => SvgPicture.asset(
            'assets/icon.svg',
            width: size,
            height: size,
          ));
}""",
    """Widget loadIcon(double size) {
  return ClipOval(
    child: Image.asset('assets/icon.png',
        width: size,
        height: size,
        fit: BoxFit.cover,
        errorBuilder: (ctx, error, stackTrace) => SvgPicture.asset(
              'assets/icon.svg',
              width: size,
              height: size,
            )),
  );
}""",
)

print("All Laimi patches applied successfully!")
